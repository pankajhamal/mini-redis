import socket
import threading
from miniredis import MiniRedis, CommandDispatcher


HOST="127.0.0.1"
PORT=6379

def handle_client(connection, address, dispatcher):
    print(f"Connected by {address}")

    buffer = b""

    try:
        while True:
            data = connection.recv(1024)

            if not data:
                break
            buffer += data

            while b"\n" in buffer:
                line, buffer = buffer.split(b"\n", 1)

                if not line:
                    continue
                
                try:
                    command_parts = line.decode("utf-8").strip().split()

                    if not command_parts:
                        continue

                    command = command_parts[0]
                    args = command_parts[1:]

                    result = dispatcher.execute(command, *args)

                    response = str(result)
                except Exception as error:
                    response = f"ERR {error}"

                connection.sendall(
                    (response + "\n").encode("utf-8")
                )
    finally:
        connection.close()
        print(f"Disconnected: {address}")


def start_server():
    db = MiniRedis()
    dispatcher = CommandDispatcher(db)

    server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    server.bind((HOST, PORT))

    server.listen()

    print(f"MiniRedis server listening on {HOST}:{PORT}")

    try:
        while True:
            connection, address = server.accept()

            client_thread = threading.Thread(
                target=handle_client,
                args = (connection, address, dispatcher)
            )
            client_thread.start()

            # handle_client(connection, address, dispatcher)
            # connection.close()
    finally:
        server.close()

if __name__ == "__main__":
    start_server()