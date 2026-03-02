from urls import urlpaths
class ClientHandle:
    def handle_client(client_socket):
        request = client_socket.recv(1024).decode()
        first_line = request.split('\n')[0]
        method, path, _ = first_line.split()

        #default path
        response_body = f"<h1>{path}</h1>"
        print(path)
        handler = urlpaths.get(path)
        print(handler)
        if handler:
            response_body=handler()
            status_line="HTTP/1.1 200 OK "
        else:
            response_body="<marquee><h1>404 Not Found</h1></marquee>"
            status_line="HTTP/1.1 404 Not Found"
        response = (
            f"{status_line}\r\n"
            "Content-Type: text/html\r\n"
            "Connection: close\r\n\r\n"
            f"{response_body}"
        )
        client_socket.sendall(response.encode())
        client_socket.close()