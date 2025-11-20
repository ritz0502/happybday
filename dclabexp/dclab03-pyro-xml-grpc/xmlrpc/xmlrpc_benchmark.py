# xmlrpc_benchmark.py
import os
import time
import csv
import statistics
import xmlrpc.client
 
try:
    import psutil
except ImportError:
    psutil = None  # optional
 
class MeasuringTransport(xmlrpc.client.Transport):
    """
    Custom Transport to measure request/response sizes (bytes).
    - Request size: len(request_body)
    - Response size: len(raw response bytes)
    """
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.last_request_size = 0
        self.last_response_size = 0
 
    def send_content(self, connection, request_body):
        self.last_request_size = len(request_body)
        super().send_content(connection, request_body)
 
    def parse_response(self, response):
        data = response.read()  # raw bytes
        self.last_response_size = len(data)
        p, u = self.getparser()
        p.feed(data)
        p.close()
        return u.close()
 
def run_benchmark(num_requests=100, n=100):
    transport = MeasuringTransport()
    proxy = xmlrpc.client.ServerProxy("http://127.0.0.1:9000/RPC2", transport=transport, allow_none=False)
 
    # warm-up
    proxy.Ping()
 
    results = []
    cpu_start_proc_time = time.process_time()
    t0 = time.perf_counter()
 
    for i in range(num_requests):
        t_req = time.perf_counter()
        value = proxy.SumNatural(n)
        t_resp = time.perf_counter()
 
        latency_ms = (t_resp - t_req) * 1000.0
        results.append({
            "req_index": i + 1,
            "n": n,
            "result": int(value),
            "latency_ms": latency_ms,
            "request_bytes": transport.last_request_size,
            "response_bytes": transport.last_response_size,
        })
 
    t1 = time.perf_counter()
    cpu_end_proc_time = time.process_time()
 
    wall_ms = (t1 - t0) * 1000.0
    cpu_ms = (cpu_end_proc_time - cpu_start_proc_time) * 1000.0
    approx_cpu_util_pct = (cpu_ms / wall_ms) * 100.0 if wall_ms > 0 else 0.0  # 1-core approximation
 
    latencies = [r["latency_ms"] for r in results]
    req_bytes = [r["request_bytes"] for r in results]
    resp_bytes = [r["response_bytes"] for r in results]
 
    summary = {
        "num_requests": num_requests,
        "n": n,
        "avg_latency_ms": statistics.mean(latencies),
        "p95_latency_ms": statistics.quantiles(latencies, n=20)[18] if len(latencies) >= 20 else max(latencies),
        "min_latency_ms": min(latencies),
        "max_latency_ms": max(latencies),
        "total_wall_ms": wall_ms,
        "throughput_req_per_sec": (num_requests / (wall_ms / 1000.0)) if wall_ms > 0 else float("inf"),
        "avg_request_bytes": statistics.mean(req_bytes),
        "avg_response_bytes": statistics.mean(resp_bytes),
        "total_tx_rx_bytes": sum(req_bytes) + sum(resp_bytes),
        "cpu_time_ms": cpu_ms,
        "approx_cpu_util_pct": approx_cpu_util_pct,
        "psutil_proc_cpu_pct": None,
    }
 
    if psutil is not None:
        # One-shot psutil CPU percent for the current process (less exact for very short runs)
        p = psutil.Process(os.getpid())
        summary["psutil_proc_cpu_pct"] = p.cpu_percent(interval=0.1)
 
    # write per-request CSV (for report + plots)
    csv_path = "xmlrpc_results.csv"
    with open(csv_path, "w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=list(results[0].keys()))
        writer.writeheader()
        writer.writerows(results)
 
    # also write a tiny summary CSV
    with open("xmlrpc_summary.csv", "w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=list(summary.keys()))
        writer.writeheader()
        writer.writerow(summary)
 
    print("== XML-RPC Benchmark Summary ==")
    for k, v in summary.items():
        print(f"{k}: {v}")
    print(f"Per-request details saved to {csv_path}")
    print("Summary saved to xmlrpc_summary.csv")
 
if __name__ == "__main__":
    # change these for your experiments: try 1, 100, 1000
    run_benchmark(num_requests=1000, n=100)

