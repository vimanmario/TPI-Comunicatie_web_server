import socket

HOST = "127.0.0.1"
PORT = 7000

with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
    s.bind((HOST, PORT))
    s.listen()
    print(f"[Server] Aștept conexiuni pe {HOST}:{PORT}...")
    conn, addr = s.accept()
    with conn:
        print(f"[Server] Conectat la {addr}")
        with open("received_via_proxy.txt", "wb") as f:
            while True:
                data = conn.recv(1024)
                if not data:
                    break
                f.write(data)
        print("[Server] Fișier primit prin proxy și salvat ca 'received_via_proxy.txt'")
