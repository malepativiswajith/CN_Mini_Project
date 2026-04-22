import socket
import time
import json

SERVER_IP = "172.20.10.6"
PORT = 12345

sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)

offset = 5
rounds = []
drifts = []
count = 1

def get_time():
    return time.time() + offset

sock.sendto(b"JOIN", (SERVER_IP, PORT))
print("Connected to server...\n")

while True:
    data, addr = sock.recvfrom(1024)

    if data == b"TIME_REQUEST":
        sock.sendto(str(get_time()).encode(), addr)

    else:
        try:
            correction = float(data.decode())

            before = get_time()
            offset += correction
            after = get_time()

            drift = abs(after - before)

            print(f"Round {count}")
            print("Before:", before)
            print("After :", after)
            print("Correction:", correction, "\n")

            rounds.append(count)
            drifts.append(drift)

            with open("berkeley_data.json", "w") as f:
                json.dump({"rounds": rounds, "drifts": drifts}, f)

            count += 1

        except:
            print("Invalid data")