import socket

PROXY_HOST = "127.0.0.1"
PROXY_PORT = 6000  # trimitem către proxy, nu direct la server

filename = "file_to_send.txt"

with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
    s.connect((PROXY_HOST, PROXY_PORT))
    print(f"[Client] Conectat la proxy {PROXY_HOST}:{PROXY_PORT}")
    with open(filename, "rb") as f:
        data = f.read(1024)
        while data:
            s.sendall(data)
            data = f.read(1024)
    print("[Client] Fișier trimis către proxy cu succes.")
