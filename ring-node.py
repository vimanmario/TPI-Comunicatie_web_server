import socket
import threading
import sys
import time

def start_node(node_id, listen_port, next_port):
    """Pornește un nod din inel."""
    def listener():
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
            s.bind(("127.0.0.1", listen_port))
            s.listen()
            print(f"[Node {node_id}] Ascultă pe portul {listen_port}...")
            conn, addr = s.accept()
            with conn:
                print(f"[Node {node_id}] Conectat de la {addr}")
                while True:
                    data = conn.recv(1024)
                    if not data:
                        break
                    message = data.decode()
                    print(f"[Node {node_id}] Primit mesaj: {message}")

                    if "END" not in message:
                        send_message(f"{message} -> Node{node_id}", next_port)
                    else:
                        print(f"[Node {node_id}] Mesajul s-a închis în inel.")

    def send_message(message, port):
        time.sleep(1)
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
            s.connect(("127.0.0.1", port))
            s.sendall(message.encode())

    listener_thread = threading.Thread(target=listener, daemon=True)
    listener_thread.start()

    if node_id == 1:
        time.sleep(2)
        print(f"[Node 1] Trimit mesaj inițial...")
        send_message("Hello from Node1", next_port)

    listener_thread.join()


if __name__ == "__main__":
    if len(sys.argv) != 4:
        print("Utilizare: python ring_node.py <node_id> <listen_port> <next_port>")
        sys.exit(1)

    node_id = int(sys.argv[1])
    listen_port = int(sys.argv[2])
    next_port = int(sys.argv[3])

    start_node(node_id, listen_port, next_port)
