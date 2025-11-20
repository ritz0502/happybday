# client.py
import socket
import datetime

client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client_socket.connect(('localhost', 8003))

print("\nConnected to server at localhost:8003")
print("Type 'exit' to close the connection.\n")

while True:
    # generate current timestamp
    timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    message = input("Press Enter to send timestamp (or type message): ")

    if message.strip().lower() == "exit":
        client_socket.send("exit".encode())
        break

    # send timestamp if no message typed
    if message.strip() == "":
        message = f"Timestamp: {timestamp}"
    else:
        message = f"{message} | Timestamp: {timestamp}"

    client_socket.send(message.encode())

    response = client_socket.recv(1024).decode()
    print("Server:", response)

client_socket.close()
print("Connection closed.")
