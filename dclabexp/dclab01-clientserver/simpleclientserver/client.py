import socket
client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client_socket.connect(('localhost', 8000))
while True:
    message = input("\n Client: ")
    client_socket.send(message.encode())
    if message.lower() == "exit":
        break
    data = client_socket.recv(1024).decode()
    print(" Received from server: {}".format(data)) # No f-string used
client_socket.close()
