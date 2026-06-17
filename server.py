import socket
import threading
from vidstream import StreamingServer

# Server Configuration
SERVER_HOST = '0.0.0.0'
SERVER_PORT = 5222

clients = []  # List of connected chat clients
screen_server = None  # VidStream server instance


def broadcast_message(message, sender_socket=None):
    """Send a message to all clients except the sender."""
    for client in clients:
        if client != sender_socket:
            try:
                client.send(message)
            except Exception as e:
                print(f"[Error] Broadcasting to client: {e}")
                client.close()
                clients.remove(client)


def handle_client(client_socket):
    """Handle communication with a single client."""
    try:
        client_name = client_socket.recv(1024).decode()
        join_message = f"[INFO] {client_name} has joined the chat."
        print(join_message)
        broadcast_message(join_message.encode(), sender_socket=None)

        while True:
            message = client_socket.recv(1024)
            if message:
                # Handle chat messages
                if message.startswith(b"/chat"):
                    formatted_message = f"{client_name}: {message[5:].decode()}"
                    broadcast_message(formatted_message.encode(), sender_socket=client_socket)

                # Handle screen sharing messages
                elif message.startswith(b"/screen"):
                    print(f"[INFO] Screen sharing data received from {client_name}.")
                    broadcast_message(message, sender_socket=client_socket)
            else:
                break
    except Exception as e:
        print(f"[Error] Handling client: {e}")
    finally:
        client_socket.close()
        if client_socket in clients:
            clients.remove(client_socket)
        leave_message = f"[INFO] {client_name} has left the chat."
        print(leave_message)
        broadcast_message(leave_message.encode(), sender_socket=None)


def start_server():
    """Start the combined server."""
    global screen_server

    # Start VidStream for screen sharing
    screen_server = StreamingServer(SERVER_HOST, 5900)
    threading.Thread(target=screen_server.start_server, daemon=True).start()
    print(f"[INFO] Screen sharing server started on {SERVER_HOST}:{5900}")

    # Start chat server
    server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server_socket.bind((SERVER_HOST, SERVER_PORT))
    server_socket.listen(5)
    print(f"[INFO] Chat server running on {SERVER_HOST}:{SERVER_PORT}")

    while True:
        client_socket, client_address = server_socket.accept()
        print(f"[NEW CONNECTION] {client_address} connected.")
        clients.append(client_socket)
        threading.Thread(target=handle_client, args=(client_socket,)).start()


if __name__ == "__main__":
    print("[STARTING] Server is starting...")
    start_server()
