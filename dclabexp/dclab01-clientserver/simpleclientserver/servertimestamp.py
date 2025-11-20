# server.py
import socket

server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server_socket.bind(('localhost', 8003))
server_socket.listen()

print("\nServer is listening on localhost:8003")

conn, addr = server_socket.accept()
print("\nConnected by {}".format(addr))

while True:
    data = conn.recv(1024).decode()
    if not data or data.lower() == "exit":
        break

    print("\nReceived from Client:", data)
    conn.send(f"Echo: {data}".encode())

conn.close()
print("Connection closed.")
