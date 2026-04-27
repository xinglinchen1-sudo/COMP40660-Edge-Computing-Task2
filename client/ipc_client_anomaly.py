import socket
import json
import time

HOST = socket.gethostbyname("ipc_server_dns_name")
PORT = 9898

latency_values = [
    22, 24, 25, 23, 26, 24, 25, 27, 29, 31,
    28, 30, 32, 35, 34, 36, 38, 40, 42, 44,
    39, 37, 35, 33, 31, 30, 28, 27, 29, 32,
    34, 36, 38, 41, 43, 45, 47, 49, 52, 55,
    58, 60, 63, 65, 68, 72, 75, 80, 95, 110,
    120, 88, 92, 97, 101, 45, 43, 41, 39, 37
]

payload = {
    "mode": "anomaly",
    "application": "V2X latency anomaly detection",
    "threshold": 90,
    "values": latency_values
}

print(f"[CLIENT-ANOMALY] Server IP resolved from ipc_server_dns_name: {HOST}")
print(f"[CLIENT-ANOMALY] Sending {len(latency_values)} latency samples")
print(f"[CLIENT-ANOMALY] Values: {latency_values}")

start = time.perf_counter()

with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as client:
    client.connect((HOST, PORT))
    client.sendall(json.dumps(payload).encode())
    data = client.recv(65536)

elapsed_ms = round((time.perf_counter() - start) * 1000, 4)
result = json.loads(data.decode())

print(f"[CLIENT-ANOMALY] Response received from server")
print(f"[CLIENT-ANOMALY] Result: {result}")
print(f"[CLIENT-ANOMALY] End-to-end offloading time (ms): {elapsed_ms}")
