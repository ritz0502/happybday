import socket
import time
import argparse
import random


def client_program(coordinator_ip, coordinator_port, client_id):
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.connect((coordinator_ip, coordinator_port))
        print(f"[Client {client_id}] Connected to coordinator {coordinator_ip}:{coordinator_port}")


        while True:
            # Request lock
            print(f"[Client {client_id}] REQUESTING lock")
            s.sendall(b"REQUEST\n")


            # Wait for GRANT
            msg = s.recv(1024).decode().strip()
            if msg == "GRANT":
                print(f"[Client {client_id}] ENTERING CS")
                time.sleep(random.randint(2, 5))  # simulate critical section
                print(f"[Client {client_id}] EXITING CS")
                s.sendall(b"RELEASE\n")


            time.sleep(random.randint(3, 6))  # wait before next request


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--id", required=True, help="Client ID (A,B,C,...)")
    parser.add_argument("--coord-ip", required=True, help="Coordinator IP")
    parser.add_argument("--coord-port", type=int, default=6000, help="Coordinator Port (default=6000)")
    args = parser.parse_args()


    client_program(args.coord_ip, args.coord_port, args.id)
