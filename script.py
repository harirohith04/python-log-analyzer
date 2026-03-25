from collections import Counter

with open("log.txt", "r") as file:
    logs = file.readlines()

ips = []

for line in logs:
    if "Failed login" in line:
        ip = line.split()[-1]
        ips.append(ip)

ip_count = Counter(ips)

for ip, count in ip_count.items():
    if count > 2:
        print(f"⚠️ Possible brute-force attack from {ip} ({count} attempts)")
