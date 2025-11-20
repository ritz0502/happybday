import socket
import time


def start_server():
   server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
   server_socket.bind(('127.0.0.1', 5000))
   server_socket.listen(5)
   print("[Server] Listening on 127.0.0.1:5000...")


   while True:
       conn, addr = server_socket.accept()
       print(f"[Server] Connection from {addr}")
       current_time = time.time()
       conn.sendall(str(current_time).encode())
       print(f"[Server] Sent time {current_time}")
       conn.close()


if __name__ == "__main__":
   start_server()