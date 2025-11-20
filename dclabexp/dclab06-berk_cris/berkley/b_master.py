import socket
import threading
import time


NODES = 3
PORT = 6000


node_times = {}
lock = threading.Lock()


def handle_node(conn, addr):
   global node_times
   try:
       data = conn.recv(1024)
       node_time = float(data.decode())
       with lock:
           node_times[addr] = node_time
       # Wait for offset from master
       while True:
           time.sleep(0.1)
           with lock:
               if addr in offsets:
                   offset = offsets[addr]
                   conn.sendall(str(offset).encode())
                   break
   except Exception as e:
       print(f"[Leader] Exception with {addr}: {e}")
   finally:
       conn.close()


def calculate_offsets():
   global node_times, offsets


   # Include master's own time
   master_time = time.time()
   with lock:
       times = list(node_times.values())
       times.append(master_time)
  
   avg_time = sum(times) / len(times)


   offsets = {}
   with lock:
       for addr, t in node_times.items():
           offsets[addr] = avg_time - t
       master_offset = avg_time - master_time


   print(f"[Leader] Master clock time: {master_time}")
   print(f"[Leader] Average time: {avg_time}")
   for addr, offset in offsets.items():
       print(f"[Leader] Sent offset {offset:.6f} to {addr}")
   print(f"[Leader] Adjusting master by {master_offset:.6f} seconds")


   return master_offset


def start_leader():
   global offsets
   server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
   server_socket.bind(('127.0.0.1', PORT))
   server_socket.listen(NODES)
   print(f"[Leader] Listening on 127.0.0.1:{PORT}...")


   threads = []
   offsets = {}


   while len(node_times) < NODES:
       conn, addr = server_socket.accept()
       print(f"[Leader] Connection from {addr}")
       t = threading.Thread(target=handle_node, args=(conn, addr))
       t.start()
       threads.append(t)


   # Give some time for all connections
   time.sleep(2)


   master_offset = calculate_offsets()


   # Sleep to allow nodes to receive offset
   time.sleep(2)


   # Apply master offset (just print here, actual clock change requires system permissions)
   print(f"[Leader] Master adjusted clock by {master_offset:.6f} seconds")


   for t in threads:
       t.join()


if __name__ == "__main__":
   start_leader()
