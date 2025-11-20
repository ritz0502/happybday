import socket
import threading
from collections import deque


HOST = "0.0.0.0"     # listen on all interfaces
PORT = 6000          # fixed port for coordinator


lock = False
queue = deque()
clients = {}  # map client address -> socket
lock_owner = None


def handle_client(conn, addr):
    global lock, lock_owner
    print(f"[Coordinator] Connected by {addr}")
    clients[addr] = conn


    try:
        while True:
            msg = conn.recv(1024).decode().strip()
            if not msg:
                break


            print(f"[Coordinator] Received: {msg} from {addr}")


            if msg == "REQUEST":
                if not lock:
                    lock = True
                    lock_owner = addr
                    conn.sendall(b"GRANT\n")
                    print(f"[Coordinator] GRANTED lock to {addr}")
                else:
                    queue.append(addr)
                    print(f"[Coordinator] {addr} added to waiting queue")


            elif msg == "RELEASE":
                if addr == lock_owner:
                    if queue:
                        next_client = queue.popleft()
                        if next_client in clients:
                            clients[next_client].sendall(b"GRANT\n")
                            lock_owner = next_client
                            print(f"[Coordinator] Passed lock to {next_client}")
                        else:
                            lock = False
                            lock_owner = None
                    else:
                        lock = False
                        lock_owner = None
                        print("[Coordinator] Lock is now FREE")
    except Exception as e:
        print(f"[Coordinator] Error: {e}")
    finally:
        conn.close()
        if addr in clients:
            del clients[addr]


def start_server():
    print("[Coordinator] Starting...")
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.bind((HOST, PORT))
        s.listen()
        print(f"[Coordinator] Listening on {HOST}:{PORT}")
        while True:
            conn, addr = s.accept()
            threading.Thread(target=handle_client, args=(conn, addr), daemon=True).start()


if __name__ == "__main__":
    start_server()
