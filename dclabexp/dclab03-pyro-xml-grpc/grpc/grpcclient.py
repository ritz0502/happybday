import grpc
import summation_pb2
import summation_pb2_grpc
import time
 
def benchmark(stub, n, requests):
    start = time.time()
    for _ in range(requests):
        stub.SumNatural(summation_pb2.Number(n=n))
    end = time.time()
    print(f"{requests} requests took {end - start:.4f} seconds")
 
def run():
    channel = grpc.insecure_channel('localhost:50051')
    stub = summation_pb2_grpc.SummationStub(channel)
 
    # Single test for n=100
    n = 100
    response = stub.SumNatural(summation_pb2.Number(n=n))
    print(f"Sum of first {n} natural numbers = {response.value}")
 
    # Benchmark tests
    print("\n--- Benchmark Results ---")
    benchmark(stub, 100, 500)
    benchmark(stub, 100, 1000)
    benchmark(stub, 100, 5000)
    benchmark(stub, 100, 50000)
 
if __name__ == '__main__':
    run()