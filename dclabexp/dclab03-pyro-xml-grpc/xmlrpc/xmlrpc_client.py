# xmlrpc_client.py
import xmlrpc.client
 
if __name__ == "__main__":
    proxy = xmlrpc.client.ServerProxy("http://127.0.0.1:9000/RPC2", allow_none=False)
    # quick health check
    print("Ping ->", proxy.Ping())
 
    n = 100  # demo matches your assignment statement
    result = proxy.SumNatural(n)
    print(f"Sum of first {n} natural numbers = {result}")
 
