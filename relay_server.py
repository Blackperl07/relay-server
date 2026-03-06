import socket
import threading

HOST = "0.0.0.0"
PORT = 9000

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.bind((HOST, PORT))
server.listen()

print("Relay server running...")

viewer = None
client = None


def forward(src, dst):
    while True:
        try:
            data = src.recv(4096)
            if not data:
                break
            dst.sendall(data)
        except:
            break


while True:

    conn, addr = server.accept()

    role = conn.recv(1024).decode()

    if role == "viewer":
        viewer = conn
        print("Viewer connected")

    elif role == "client":
        client = conn
        print("Client connected")

    if viewer and client:

        print("Connecting viewer and client")

        threading.Thread(target=forward, args=(viewer, client)).start()
        threading.Thread(target=forward, args=(client, viewer)).start()
