import socket
import threading

PROXY_HOST = "127.0.0.1"
PROXY_PORT = 6000
SERVER_HOST = "127.0.0.1"
SERVER_PORT = 7000


def handle_client(conn, addr):
    print(f"[Proxy] Conectat de la client {addr}")
    # Conectează proxy-ul la serverul final
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as server_sock:
        server_sock.connect((SERVER_HOST, SERVER_PORT))
        while True:
            data = conn.recv(1024)
            if not data:
                break
            server_sock.sendall(data)
    print("[Proxy] Transfer complet de la client către server.")
    conn.close()


with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
    s.bind((PROXY_HOST, PROXY_PORT))
    s.listen()
    print(f"[Proxy] Aștept conexiuni pe {PROXY_HOST}:{PROXY_PORT}...")
    while True:
        conn, addr = s.accept()
        thread = threading.Thread(target=handle_client, args=(conn, addr))
        thread.start()
