import socket
import sys
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parent.parent
if str(ROOT_DIR) not in sys.path:
    sys.path.insert(0, str(ROOT_DIR))

from socket_server.router import handel_request

HOST = "127.0.0.1"
PORT = 8010


def start_server():
    server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server_socket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    server_socket.bind((HOST, PORT))
    server_socket.listen(5)

    print(f"Server running on http://{HOST}:{PORT}")

    while True:
        client_socket, client_address = server_socket.accept()
        print(f"Connected: {client_address}")

        request = client_socket.recv(4096)
        response = handel_request(request)
        client_socket.sendall(response.encode("utf-8"))
        client_socket.close()


if __name__ == "__main__":
    start_server()
