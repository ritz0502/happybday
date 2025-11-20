import socket
import time


def synchronize_time():
   client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
   client_socket.connect(('127.0.0.1', 5000))


   t0 = time.time()  # Time request sent
   client_socket.sendall(b"Time request")  # Not necessary but for clarity
   server_time_bytes = client_socket.recv(1024)
   t1 = time.time()  # Time response received


   server_time = float(server_time_bytes.decode())


   rtt = t1 - t0
   one_way_delay = rtt / 2
   adjusted_time = server_time + one_way_delay


   print(f"[Client] Sent request at t0 = {t0}")
   print(f"[Client] Received server time = {server_time} at t1 = {t1}")
   print(f"[Client] RTT = {rtt} seconds")
   print(f"[Client] Estimated one-way delay = {one_way_delay} seconds")
   print(f"[Client] Adjusted time should be: {adjusted_time}")


   client_socket.close()


if __name__ == "__main__":
   synchronize_time()