import socket
import time
import json

SERVER_IP = "172.20.10.6"
PORT = 12346

sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
sock.settimeout(5)

offset = -4
rounds = []
rtts = []
count = 1

def get_time():
    return time.time() + offset

while True:
    try:
        print(f"\nRound {count}")

        T0 = time.time()
        sock.sendto(b"TIME_REQUEST", (SERVER_IP, PORT))

        data, _ = sock.recvfrom(1024)
        T1 = time.time()

        server_time = float(data.decode())

        RTT = T1 - T0
        estimated = server_time + (RTT / 2)

        before = get_time()
        correction = estimated - before
        offset += correction
        after = get_time()

        print("Before:", before)
        print("After :", after)
        print("RTT:", RTT)

        rounds.append(count)
        rtts.append(RTT)

        with open("cristian_data.json", "w") as f:
            json.dump({"rounds": rounds, "rtts": rtts}, f)

        count += 1

    except Exception as e:
        print("Error:", e)

    time.sleep(5)