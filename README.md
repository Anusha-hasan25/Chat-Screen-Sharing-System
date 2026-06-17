# Chat & Screen Sharing System

This is a **console-based chat and screen sharing system** built using **Python**.  
The system uses **socket programming and multithreading** for real-time chat communication and integrates the **VidStream library** to enable live screen sharing between connected clients.

## Technology Stack

- Python 3
- Socket Programming (TCP)
- Multithreading
- VidStream Library (for screen sharing)
- Client–Server Architecture

## Features

- Multi-client chat system using TCP sockets  
- Real-time message broadcasting to connected clients  
- Screen sharing using the VidStream library  
- Separate threads for handling multiple clients concurrently  
- Console-based menu-driven client interface  
- Client join and leave notifications  

## System Architecture

### Server
- Handles multiple client connections
- Broadcasts chat messages to all connected clients
- Runs a separate screen sharing server on a dedicated port

### Client
- Connects to the central chat server
- Sends and receives chat messages
- Streams screen content using VidStream

## How to Run

### 1. Clone the Repository
```bash
git clone https://github.com/yourusername/Chat-Screen-Sharing-System.git
cd Chat-Screen-Sharing-System
