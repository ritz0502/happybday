import argparse
import socket
import threading
import time
import json


ACK_TIMEOUT = 2  # seconds to wait for ack


class Node:
    def __init__(self, node_id, n, nodes, initial_holder=False):
        self.id = node_id
        self.n = n
        self.nodes = nodes  # [(host, port), ...]
        self.host, self.port = self.nodes[self.id]
        self.has_token = initial_holder
        self.lock = threading.Lock()


        self.sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        self.sock.bind((self.host, self.port))
        self.sock.settimeout(0.5)


        print(f"[Node {self.id}] Started at {self.host}:{self.port}, initial_holder={self.has_token}")


    def send_token(self):
        """Pass token to next available node"""
        for i in range(1, self.n + 1):
            next_id = (self.id + i) % self.n
            nhost, nport = self.nodes[next_id]


            try:
                msg = {"type": "TOKEN", "from": self.id}
                self.sock.sendto(json.dumps(msg).encode(), (nhost, nport))
                print(f"[Node {self.id}] Sent token → Node {next_id}, waiting for ACK...")


                # wait for ack
                ack = self.wait_for_ack(next_id)
                if ack:
                    print(f"[Node {self.id}] ACK received from Node {next_id}")
                    self.has_token = False
                    return
                else:
                    print(f"[Node {self.id}] No ACK from Node {next_id}, trying next node...")
            except Exception as e:
                print(f"[Node {self.id}] Error sending to Node {next_id}: {e}")


        print(f"[Node {self.id}] No alive nodes found!")


    def wait_for_ack(self, expected_id):
        """Wait for ack with timeout"""
        start = time.time()
        while time.time() - start < ACK_TIMEOUT:
            try:
                data, _ = self.sock.recvfrom(1024)
                msg = json.loads(data.decode())
                if msg.get("type") == "ACK" and msg.get("from") == expected_id:
                    return True
                else:
                    # push message back to be handled by listener
                    self.handle_message(msg)
            except socket.timeout:
                continue
        return False


    def listen(self):
        while True:
            try:
                data, addr = self.sock.recvfrom(1024)
                msg = json.loads(data.decode())
                self.handle_message(msg, addr)
            except socket.timeout:
                continue
            except Exception:
                continue


    def handle_message(self, msg, addr=None):
        if msg["type"] == "TOKEN":
            with self.lock:
                self.has_token = True
            sender_id = msg.get("from")
            if addr:
                # send ack back
                ack = {"type": "ACK", "from": self.id}
                self.sock.sendto(json.dumps(ack).encode(), addr)
            print(f"[Node {self.id}] Received token from Node {sender_id}")


    def run(self):
        threading.Thread(target=self.listen, daemon=True).start()
        while True:
            time.sleep(3)
            if self.has_token:
                print(f"[Node {self.id}] ENTERING CS")
                time.sleep(2)
                print(f"[Node {self.id}] EXITING CS")
                self.send_token()


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--id", type=int, required=True)
    parser.add_argument("--n", type=int, required=True)
    parser.add_argument("--nodes", type=str, required=True, help="Comma separated list of host:port")
    parser.add_argument("--initial-holder", action="store_true")
    args = parser.parse_args()


    nodes = []
    for item in args.nodes.split(","):
        host, port = item.split(":")
        nodes.append((host, int(port)))


    node = Node(args.id, args.n, nodes, args.initial_holder)
    node.run()


