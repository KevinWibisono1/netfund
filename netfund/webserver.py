from socket import *
import sys

serverPort = 6789
serverSocket = socket(AF_INET, SOCK_STREAM)
serverSocket.bind(("", serverPort))
serverSocket.listen(1)
print("The server is ready to receive")

while True:
    print("Ready to serve...")
    connectionSocket, addr = serverSocket.accept()

    try:
        message = connectionSocket.recv(2048).decode()
        filename = message.split()[1]
        f = open(filename[1:])
        outputdata = f.read()
        # Send HTTP header
        connectionSocket.send("HTTP/1.0 200 OK\r\nContent-Type: text/html\r\n\r\n".encode())
        # Send file content
        connectionSocket.send(outputdata.encode())
        connectionSocket.close()
    except IOError:
        connectionSocket.send("HTTP/1.0 404 Not Found\r\n\r\n".encode())
        connectionSocket.send("<html><body><h1>404 Not Found</h1></body></html>".encode())
        connectionSocket.close()
