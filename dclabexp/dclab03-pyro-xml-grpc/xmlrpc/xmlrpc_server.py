# xmlrpc_server.py
from xmlrpc.server import SimpleXMLRPCServer
from xmlrpc.server import SimpleXMLRPCRequestHandler
 
# Restrict to a sane path for security (optional)
class RequestHandler(SimpleXMLRPCRequestHandler):
    rpc_paths = ("/RPC2",)
 
def sum_natural(n: int) -> int:
    """Return sum of first n natural numbers via closed-form: n*(n+1)//2."""
    if n < 0:
        raise ValueError("n must be non-negative")
    return n * (n + 1) // 2
 
def ping() -> str:
    """Health check."""
    return "ok"
 
if __name__ == "__main__":
    HOST, PORT = "127.0.0.1", 9000  # matches your Lab 3 example port
    with SimpleXMLRPCServer((HOST, PORT), requestHandler=RequestHandler, allow_none=False, logRequests=True) as server:
        print(f"📡 XML-RPC Summation Server running on http://{HOST}:{PORT}/RPC2")
        # keep the same “shape” as gRPC: one method that takes n and returns value
        server.register_function(sum_natural, "SumNatural")
        server.register_function(ping, "Ping")
        server.serve_forever()
 
