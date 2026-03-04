import sys
import socket
from datetime import datetime as dt

# python3 portscanner.py <ip>

target_input = input("Enter target IP or domain: ")
target = socket.gethostbyname(target_input)

# Banner
print("-" * 50)
print("Target IP :", target)
time1 = dt.now()
print("Start TIME :", time1)
print("-" * 50)

check = False

try:
    for port in range(80, 100):
        s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        socket.setdefaulttimeout(0.9)

        print(f"Scanning port: {port}")

        result = s.connect_ex((target, port))
        if result == 0:
            check = True
            print(f"OPEN PORT FOUND: {port}")

        s.close()

except KeyboardInterrupt:
    print("\nScan interrupted by user")
    sys.exit()

except socket.gaierror:
    print("Hostname could not be resolved")
    sys.exit()

except socket.error:
    print("Could not connect to server")
    sys.exit()

# End time
time2 = dt.now()

if not check:
    print("No open ports found.")

print("\nTime taken:", time2 - time1)
print("-" * 50)
