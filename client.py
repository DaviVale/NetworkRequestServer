
import socket

HOST = "127.0.0.1"
PORT = 5000

def show_menu():
    """Display the request options for the user."""
    print("\n=== NETWORK REQUEST CLIENT ===")
    print("1. Echo a message")
    print("2. Change text to uppercase")
    print("3. Get server date and time")
    print("4. Exit")

def get_request(choice):
    """Create a request based on the menu option."""
    if choice == "3":
        return "TIME"

    if choice == "1" or choice == "2":
        message = input("Enter your message: ").strip()

        if not message:
            print("The message cannot be empty.")
            return None

        if len(message) > 200:
            print("Please enter no more than 200 characters.")
            return None

        if choice == "1":
            return "ECHO|" + message
        else:
            return "UPPERCASE|" + message

    print("Invalid option. Please try again.")
    return None

def send_request(request):
    """Connect to the server, send a request, and read its response."""
    try:
        with socket.create_connection((HOST, PORT), timeout=5) as client:
            client.settimeout(10)
            client.sendall((request + "\n").encode("utf-8"))

            # Read the response until its ending newline.
            with client.makefile("r", encoding="utf-8") as reader:
                response = reader.readline().strip()

            if response:
                print(f"Server response: {response}")
            else:
                print("The server did not send a response.")
    except ConnectionRefusedError:
        print("Cannot connect. Start server.py first.")
    except socket.timeout:
        print("The connection took too long.")
    except OSError as error:
        print(f"Network error: {error}")

def main():
    """Keep showing the menu until the user chooses Exit."""
    print("Welcome! This program sends requests to a TCP server.")

    while True:
        show_menu()
        choice = input("Choose an option: ").strip()

        if choice == "4":
            print("Goodbye!")
            break

        request = get_request(choice)

        if request is not None:
            send_request(request)

if __name__ == "__main__":
    main()
