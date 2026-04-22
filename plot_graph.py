import json
import matplotlib.pyplot as plt

# Berkeley
try:
    with open("berkeley_data.json") as f:
        data = json.load(f)
        plt.figure()
        plt.plot(data["rounds"], data["drifts"], marker='o')
        plt.title("Berkeley Drift Reduction")
        plt.xlabel("Rounds")
        plt.ylabel("Drift")
        plt.grid()
except:
    print("No Berkeley data")

# Cristian
try:
    with open("cristian_data.json") as f:
        data = json.load(f)
        plt.figure()
        plt.plot(data["rounds"], data["rtts"], marker='x')
        plt.title("Cristian RTT")
        plt.xlabel("Rounds")
        plt.ylabel("RTT")
        plt.grid()
except:
    print("No Cristian data")

# Comparison
labels = ["Berkeley", "Cristian", "NTP"]
values = [0.5, 0.2, 0.001]  # relative comparison

plt.figure()
plt.bar(labels, values)
plt.title("Algorithm Comparison")
plt.ylabel("Error / Delay")

plt.show()