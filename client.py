import socket
import threading
from vidstream import ScreenShareClient

SERVER_HOST = '192.168.100.5'  # Replace with your server's IP
SERVER_PORT = 5222

stop_screen_sharing = threading.Event()


def receive_messages(client_socket):
    """Continuously receive messages from the server."""
    while True:
        try:
            message = client_socket.recv(1024).decode()
            print(f"\n{message}")
        except Exception as e:
            print(f"[Error] Receiving message: {e}")
            break


def chat_mode(client_socket):
    """Send chat messages to the server."""
    print("\n[CHAT MODE] Type '/exit' to return to the main menu.")
    while True:
        message = input("You: ")
        if message:
            client_socket.send(f"/chat {message}".encode())
        if message == '/exit':
            print("[INFO] Exiting chat mode.")
            break


def screen_sharing_mode():
    """Start screen sharing using VidStream."""
    try:
        screen_client = ScreenShareClient(SERVER_HOST, 5900)
        t = threading.Thread(target=screen_client.start_stream)
        t.daemon = True
        t.start()
        print("[INFO] Screen sharing started. Type 'exit' to stop.")
        while input("").lower() != "exit":
            print("[INFO] Screen sharing in progress...")
        screen_client.stop_stream()
        print("[INFO] Screen sharing stopped.")
    except Exception as e:
        print(f"[Error] During screen sharing: {e}")


def start_client():
    """Start the client."""
    print("[STARTING] Connecting to the server...")
    client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    try:
        client_socket.connect((SERVER_HOST, SERVER_PORT))
    except Exception as e:
        print(f"[Error] Unable to connect to the server: {e}")
        return

    name = input("[INPUT] Enter your name: ")
    client_socket.send(name.encode())
    print(f"[CONNECTED] Welcome, {name}!")

    threading.Thread(target=receive_messages, args=(client_socket,), daemon=True).start()

    while True:
        print("\n[MAIN MENU]")
        print("1. Chat")
        print("2. Screen Sharing")
        print("0. Exit")
        choice = input("[INPUT] Enter your choice (1/2/0): ")

        if choice == '1':
            chat_mode(client_socket)
        elif choice == '2':
            screen_sharing_mode()
        elif choice == '0':
            print("[INFO] Disconnecting...")
            client_socket.close()
            print("[INFO] Disconnected.")
            break
        else:
            print("[ERROR] Invalid choice. Please try again.")


if __name__ == "__main__":
    start_client()
