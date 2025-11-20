import grpc
from concurrent import futures
import summation_pb2
import summation_pb2_grpc
 
class SummationServicer(summation_pb2_grpc.SummationServicer):
    def SumNatural(self, request, context):
        n = request.n
        result = n * (n + 1) // 2   # sum formula
        return summation_pb2.Result(value=result)
 
def serve():
    server = grpc.server(futures.ThreadPoolExecutor(max_workers=4))
    summation_pb2_grpc.add_SummationServicer_to_server(SummationServicer(), server)
    server.add_insecure_port('[::]:50051')
    print("gRPC Summation Server running on port 50051...")
    server.start()
    server.wait_for_termination()
 
if __name__ == '__main__':
    serve()