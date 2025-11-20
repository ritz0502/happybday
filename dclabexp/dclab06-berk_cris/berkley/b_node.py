import socket
import time


PORT = 6000


def start_node():
   client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
   client_socket.connect(('127.0.0.1', PORT))


   local_time = time.time()
   print(f"[Client] Local clock before sync: {local_time}")


   # Send local time to leader
   client_socket.sendall(str(local_time).encode())


   # Receive offset
   offset_bytes = client_socket.recv(1024)
   offset = float(offset_bytes.decode())


   adjusted_time = local_time + offset


   print(f"[Client] Offset received: {offset}")
   print(f"[Client] Local clock after sync: {adjusted_time}")


   client_socket.close()


if __name__ == "__main__":
   start_node()