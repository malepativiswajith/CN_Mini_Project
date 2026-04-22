import ntplib
from time import ctime

client = ntplib.NTPClient()

try:
    response = client.request('time.google.com')
    print("NTP Time:", ctime(response.tx_time))
except Exception as e:
    print("Error:", e)