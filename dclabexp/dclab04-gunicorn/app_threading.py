import numpy as np
import threading
import queue
import time
from flask import Flask, jsonify

app = Flask(__name__)

def worker_thread(A, B, start, end, q):
    part = np.dot(A[start:end], B)
    q.put((start, part))

def multiply_matrix_threads(A, B, num_threads=4):
    rows = A.shape[0]
    result = np.zeros((rows, B.shape[1]), dtype=np.int64)
    q = queue.Queue()
    threads = []

    chunk = rows // num_threads

    for i in range(num_threads):
        start = i * chunk
        end = rows if i == num_threads - 1 else (i + 1) * chunk
        t = threading.Thread(target=worker_thread, args=(A, B, start, end, q))
        threads.append(t)
        t.start()

    for t in threads:
        t.join()

    while not q.empty():
        start, part = q.get()
        result[start:start + part.shape[0]] = part

    return result

@app.route("/multithreading")
def threading_multiply():
    N = 500
    A = np.random.randint(0, 100, (N, N))
    B = np.random.randint(0, 100, (N, N))

    t0 = time.time()
    result = multiply_matrix_threads(A, B, num_threads=4)
    t1 = time.time()

    return jsonify({
        "status": "ok",
        "method": "Multithreading",
        "operation": "Matrix Multiplication",
        "execution_time_sec": round(t1 - t0, 4),
        "sample": result[0, :10].tolist()
    })

@app.route("/")
def index():
    return "Matrix Multiplication (Multithreading) API"

if __name__ == "__main__":
    app.run(debug=True, port=8003)
