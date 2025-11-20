#Client:
import Pyro5.api
import time


def benchmark(server, requests):
    start = time.time()
    for _ in range(requests):
        server.sum_first_n(100)
    end = time.time()
    return end - start


def main():
    # Connect to server using Name Server
    math_server = Pyro5.api.Proxy("PYRONAME:math.server")


    # Test single call
    result = math_server.sum_first_n(100)
    print("Sum of first 100 natural numbers:", result)


    # Benchmark different request loads
    test_cases = [500, 1000, 5000, 50000]
    print("\n--- Benchmark Results ---")
    for requests in test_cases:
        time_taken = benchmark(math_server, requests)
        print(f"{requests} requests took {time_taken:.4f} seconds")


if __name__ == "__main__":
    main()