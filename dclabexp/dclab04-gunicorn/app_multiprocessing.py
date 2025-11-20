import numpy as np
import multiprocessing as mp
import time
from flask import Flask, jsonify

mp.set_start_method("spawn", force=True)
app = Flask(__name__)

def worker_process(A, B, start, end, queue):
    part = np.dot(A[start:end], B)
    queue.put((start, part))

def multiply_matrix_processes(A, B, num_processes=4):
    rows = A.shape[0]
    result = np.zeros((rows, B.shape[1]), dtype=np.int64)

    queue = mp.Queue()
    procs = []
    chunk = rows // num_processes

    for i in range(num_processes):
        start = i * chunk
        end = rows if i == num_processes - 1 else (i + 1) * chunk
        p = mp.Process(target=worker_process, args=(A, B, start, end, queue))
        procs.append(p)
        p.start()

    for p in procs:
        p.join()

    while not queue.empty():
        start, part = queue.get()
        result[start:start + part.shape[0]] = part

    return result

@app.route("/multiprocessing")
def processing_multiply():
    N = 500
    A = np.random.randint(0, 100, (N, N))
    B = np.random.randint(0, 100, (N, N))

    t0 = time.time()
    result = multiply_matrix_processes(A, B, num_processes=4)
    t1 = time.time()

    return jsonify({
        "status": "ok",
        "method": "Multiprocessing",
        "operation": "Matrix Multiplication",
        "execution_time_sec": round(t1 - t0, 4),
        "sample": result[0, :10].tolist()
    })

@app.route("/")
def index():
    return "Matrix Multiplication (Multiprocessing) API"

if __name__ == "__main__":
    app.run(debug=True, port=8002)
