import socket
import random
import time

client_clock = 0

def lamport_tick():
    global client_clock
    client_clock += 1
    return client_clock

def start_client(server_ip='127.0.0.1', server_port=5000):
    global client_clock
    while True:
        client_clock = lamport_tick()
        print(f"Client clock on sending: {client_clock}")

        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.connect((server_ip, server_port))
        sock.send(str(client_clock).encode())

        server_reply = sock.recv(1024).decode()
        print(f"Server replied with updated time: {server_reply}\n")
        sock.close()

        time.sleep(random.randint(2, 5))  # simulate random event times

if __name__ == "__main__":
    start_client()
