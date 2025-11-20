#Server:
import Pyro5.api


# Define a class with the remote function
@Pyro5.api.expose
class MathServer:
    def sum_first_n(self, n=100):
        return sum(range(1, n+1))


def main():
    # Start Pyro5 Daemon
    with Pyro5.api.Daemon() as daemon:
        # Locate Name Server
        ns = Pyro5.api.locate_ns()


        # Register the MathServer class with the daemon
        uri = daemon.register(MathServer)


        # Register with a name so clients can use "PYRONAME:math.server"
        ns.register("math.server", uri)


        print("Server registered. Ready.")
        daemon.requestLoop()


if __name__ == "__main__":
    main()