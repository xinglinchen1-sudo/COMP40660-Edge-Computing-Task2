import socket
import json
import time

HOST = socket.gethostbyname("ipc_server_dns_name")
PORT = 9898

values = [
    12, 18, 25, 30, 22, 19, 24, 28, 35, 40,
    21, 23, 27, 31, 29, 33, 36, 38, 41, 45,
    20, 26, 32, 34, 37, 39, 42, 44, 46, 48,
    16, 17, 18, 22, 24, 26, 28, 30, 43, 47,
    49, 50, 52, 54, 56, 58, 60, 62, 64, 66
]

payload = {
    "mode": "stats",
    "values": values
}

print(f"[CLIENT] Server IP resolved from ipc_server_dns_name: {HOST}")
print(f"[CLIENT] Sending {len(values)} values")
print(f"[CLIENT] Values: {values}")

start = time.perf_counter()

with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as client:
    client.connect((HOST, PORT))
    client.sendall(json.dumps(payload).encode())
    data = client.recv(65536)

elapsed_ms = round((time.perf_counter() - start) * 1000, 4)
result = json.loads(data.decode())

print(f"[CLIENT] Response received from server")
print(f"[CLIENT] Result: {result}")
print(f"[CLIENT] End-to-end offloading time (ms): {elapsed_ms}")
