import socket
import time

PORT = 12345

sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
sock.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
sock.bind(("", PORT))

clients = []

print("Berkeley Server Started...\n")

# STEP 1: Wait for client
while True:
    data, addr = sock.recvfrom(1024)
    msg = data.decode()

    if addr not in clients:
        clients.append(addr)
        print("Client connected:", addr)

    if msg == "JOIN":
        print("Client ready")
        break   # 🔥 EXIT after first client joins

# STEP 2: Continuous sync loop
while True:
    print("\n--- Synchronization Started ---")

    times = {}

    # Send TIME_REQUEST
    for c in clients:
        sock.sendto(b"TIME_REQUEST", c)

    start = time.time()

    # Receive times
    while len(times) < len(clients):
        if time.time() - start > 3:
            print("Timeout")
            break

        try:
            sock.settimeout(1)
            data, addr = sock.recvfrom(1024)
            msg = data.decode()

            if msg == "JOIN":
                continue

            times[addr] = float(msg)

        except:
            continue

    if not times:
        print("No responses")
        continue

    # Compute average
    server_time = time.time()
    avg = (sum(times.values()) + server_time) / (len(times) + 1)

    print("Average Time:", avg)

    # Send correction
    for c in clients:
        if c in times:
            correction = avg - times[c]
            sock.sendto(str(correction).encode(), c)

    print("--- Sync Completed ---\n")

    time.sleep(5)