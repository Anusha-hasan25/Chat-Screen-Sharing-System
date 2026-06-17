# 🖥️ Python Chat & Screen Sharing System

A lightweight, console-based application that brings together real-time text communication and live screen sharing. Built entirely in Python, this project leverages TCP socket programming, multithreading, and the VidStream library to deliver a seamless client-server networking experience.

## 🛠️ Technology Stack
* **Core Language:** Python 3
* **Networking:** TCP Socket Programming
* **Concurrency:** Multithreading (for parallel client handling)
* **Media Streaming:** VidStream Library
* **Design Pattern:** Client-Server Architecture

## ✨ Key Features
* **Multi-Client Chat:** Supports concurrent users in a single, centralized chat room via TCP sockets.
* **Instant Broadcasting:** Relays incoming messages to all active clients in real-time.
* **Live Screen Sharing:** Integrates VidStream to capture and broadcast the user's screen seamlessly.
* **Asynchronous Execution:** Utilizes separate threads to manage multiple client connections and background processes simultaneously.
* **Interactive Interface:** Features a clean, menu-driven console interface for easy navigation.
* **Status Alerts:** Automatically notifies the chat room when users join or disconnect.

## 🏗️ System Architecture

### Server Application
* Manages inbound connections from multiple clients.
* Acts as the central hub, broadcasting messages across the network.
* Hosts a dedicated screen-sharing server on an independent port.

### Client Application
* Establishes a connection to the main chat server.
* Handles both the transmission and reception of live chat messages.
* Captures and streams screen data directly using VidStream.

## 🚀 Getting Started

### 1. Clone the Repository
```bash
git clone [https://github.com/Anusha-hasan25/Chat-Screen-Sharing-System.git](https://github.com/Anusha-hasan25/Chat-Screen-Sharing-System.git)
cd Chat-Screen-Sharing-System
