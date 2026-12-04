
# Overview

Network Request Server is a simple program that allows a client and a server to communicate using Python.

The program has three types of requests: ECHO, UPPERCASE, and TIME. ECHO sends a message back, UPPERCASE changes text to capital letters, and TIME shows the server's current date and time.

To use the program, first run server.py in a terminal. Then open another terminal and run client.py. The client displays a menu where the user can choose a request.

I created this software to learn how computers communicate over a network and practice using Python sockets.

[Software Demo Video](https://youtu.be/PEKZkTEwGKg)

# Network Communication

I used the client-server model. The client sends requests, and the server processes them and sends responses back.

The program uses TCP on port 5000. Both programs run on the same computer using 127.0.0.1 (localhost).

Messages are sent as text using UTF-8 encoding. ECHO and UPPERCASE requests use a command followed by a vertical bar and a message, such as ECHO|Hello. The TIME request only sends TIME. Each request and response ends with a newline.

# Development Environment

I used Visual Studio Code and the terminal to write, run, and test the program.

I wrote the software in Python using the socket library for network communication and datetime to get the server's date and time. No external libraries were needed.

# Useful Websites

* [Python Socket Documentation](https://docs.python.org/3/library/socket.html)
* [Python Datetime Documentation](https://docs.python.org/3/library/datetime.html)

# Future Work

* Allow clients to connect from other computers.
* Support more types of requests.
* Allow multiple clients to connect at the same time.
