import socket

# Initialize server clock
server_clock = 0

def lamport_update(received_time):
    global server_clock
    server_clock = max(server_clock, received_time) + 1
    return server_clock

def start_server(host='0.0.0.0', port=5000):
    global server_clock
    print("Starting Lamport Clock Server…")
    server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server_socket.bind((host, port))
    server_socket.listen(5)
    print(f"Server is listening on {host}:{port}")

    while True:
        conn, addr = server_socket.accept()
        print(f"Connected by {addr}")
        data = conn.recv(1024).decode()
        if not data:
            break
        client_time = int(data)
        print(f"Received client time: {client_time}")
        updated_time = lamport_update(client_time)
        print(f"Updated server clock: {updated_time}")
        conn.send(str(updated_time).encode())
        conn.close()

if __name__ == "__main__":
    start_server()

