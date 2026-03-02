import threading
import socket
import json
import sys

from handle_client import ClientHandle

host='0.0.0.0'
try:
    port=int(sys.argv[2])
except (IndexError,ValueError):
    port=8080
server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
def socket_connection():
    
    server.bind((host, port))
    server.listen(5)
    print(f"Server running on http://{host}:{port}")


try:
    command=sys.argv[1]

    if command == "runserver":
        if __name__=="__main__":
            socket_connection()
            while True:
                client_socket, addr = server.accept()
                threading.Thread(target=ClientHandle.handle_client, args=(client_socket,)).start()
    else: print(f'Do you mean {command} or runserver?')

except IndexError:
    print("Please provide command to operate")