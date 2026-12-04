
import socket
from datetime import datetime

HOST = "127.0.0.1"
PORT = 5000

def process_request(request):
    """Read a client request and prepare a response."""
    parts = request.split("|", 1)
    command = parts[0].upper()

    if command == "TIME":
        current_time = datetime.now()
        return current_time.strftime("Server time: %Y-%m-%d %H:%M:%S")

    if len(parts) < 2:
        return "Error: This request needs a message."

    message = parts[1]

    if not message.strip():
        return "Error: The message cannot be empty."

    if command == "ECHO":
        return "Echo: " + message
    elif command == "UPPERCASE":
        return "Uppercase: " + message.upper()
    else:
        return "Error: Unknown request type."

def handle_client(connection, address):
    """Receive one request and send the response to the client."""
    print(f"Client connected: {address}")
    connection.settimeout(10)

    try:
        # A newline marks the end of each request.
        with connection.makefile("r", encoding="utf-8") as reader:
            request = reader.readline().strip()

        if not request:
            print("Client sent an empty request.")
            return

        print(f"Request received: {request}")
        response = process_request(request)
        connection.sendall((response + "\n").encode("utf-8"))
        print(f"Response sent: {response}")
    except (socket.timeout, OSError, UnicodeError) as error:
        print(f"Connection error: {error}")
    finally:
        print("Client disconnected.\n")

def start_server():
    """Start the TCP server and wait for client connections."""
    try:
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as server:
            server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
            server.bind((HOST, PORT))
            server.listen()
            print("=== NETWORK REQUEST SERVER ===")
            print(f"Server running on {HOST}:{PORT}")
            print("Press Ctrl+C to stop the server.\n")

            while True:
                connection, address = server.accept()
                with connection:
                    handle_client(connection, address)
    except KeyboardInterrupt:
        print("\nServer stopped by user.")
    except OSError as error:
        print(f"Could not start the server: {error}")

if __name__ == "__main__":
    start_server()
