import socket

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
server.bind(("127.0.0.1", 8080))
server.listen()
print("Waiting for a connection on port 8080...")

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
        response = (
            "HTTP/1.1 200 OK\r\n"
            "Content-Type: text/plain\r\n"
            f"Content-Length: {len(body)}\r\n"
            "Connection: close\r\n"
            "\r\n"
        ).encode() + body
        conn.sendall(response)
    
    conn.close()