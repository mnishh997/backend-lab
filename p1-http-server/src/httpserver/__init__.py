import socket

from dataclasses import dataclass

@dataclass
class Request:
    method: str
    path: str
    query: dict
    headers: dict
    body: bytes

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
server.bind(("127.0.0.1", 8080))
server.listen()
print("Waiting for a connection on port 8080...")

def send_400(conn):
    conn.sendall(
        b"HTTP/1.1 400 Bad Request\r\n"
        b"Content-Length: 0\r\n"
        b"Connection: close\r\n"
        b"\r\n"
    )
    conn.close()

while True:                       # outer loop: pick up the next caller
    conn, addr = server.accept()
    print("Someone connected from", addr)
                  
    buffer = b""                          # 1
    while b"\r\n\r\n" not in buffer:      # 2
        data = conn.recv(1024)            # 3
        if data == b"":                   # 4
            print("Client hung up")
            break
        buffer += data                    # 5

    if b"\r\n\r\n" in buffer:             # 6
        print(buffer.decode())
        body = b"Hello from my server!"
        lines = buffer.decode().split("\r\n")
        parts = lines[0].split(" ")
        if len(parts) != 3:
            send_400(conn)
            continue
        method, path, version = parts
        if not path.startswith("/") or not version.startswith("HTTP/"):
            send_400(conn)
            continue
                   
        
        headers = {}
        bad = False
        for line in lines[1:]:
            if line == "":
                break
            nameValuePar = line.split(":", 1)
            if len(nameValuePar) != 2:
                bad = True
                break
            name, value = line.split(":", 1)
            headers[name.lower()] = value.strip()
        if bad :
            send_400(conn)
            continue

        queryStrings = {}
        path, _, query_string = path.partition("?")
        print("PATH:", path, "QUERY:", query_string)
        query_string_pairs = query_string.split("&")

        for query_string_pair in query_string_pairs:
            if query_string_pair == "":
                continue
            key, _, value = query_string_pair.partition("=")
            queryStrings[key] = value

        print(queryStrings)

        length = int(headers.get("content-length", 0))
        request_body = buffer.split(b"\r\n\r\n", 1)[1]
        while len(request_body) < length:
            data = conn.recv(1024)
            if data == b"":
                break
            request_body += data
        request = Request(method, path, queryStrings, headers, request_body)
        print(request)
        print("BODY:", request_body)
        print(headers)
        print("METHOD:", method, "PATH:", path, "VERSION:", version)
        response = (
            "HTTP/1.1 200 OK\r\n"
            "Content-Type: text/plain\r\n"
            f"Content-Length: {len(body)}\r\n"
            "Connection: close\r\n"
            "\r\n"
        ).encode() + body
        conn.sendall(response)
    
    conn.close()