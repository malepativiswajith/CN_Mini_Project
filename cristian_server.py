import socket
import time

PORT = 12346

sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
sock.bind(("", PORT))

print("Cristian Server Running...\n")

while True:
    data, addr = sock.recvfrom(1024)
    print("Request from:", addr)

    if data == b"TIME_REQUEST":
        server_time = time.time()
        sock.sendto(str(server_time).encode(), addr)