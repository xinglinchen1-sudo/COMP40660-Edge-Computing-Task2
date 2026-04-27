import socket
import json
import statistics
import time

HOST = "0.0.0.0"
PORT = 9898

def handle_stats(values):
    return {
        "mode": "stats",
        "count": len(values),
        "mean": round(statistics.mean(values), 4),
        "median": round(statistics.median(values), 4),
        "std_dev": round(statistics.pstdev(values), 4)
    }

def handle_anomaly(values, threshold):
    anomalies = [v for v in values if v > threshold]
    ratio = len(anomalies) / len(values) if values else 0
    status = "ALERT" if ratio >= 0.1 else "NORMAL"
    return {
        "mode": "anomaly",
        "count": len(values),
        "threshold": threshold,
        "anomaly_count": len(anomalies),
        "anomaly_ratio": round(ratio, 4),
        "max_value": max(values) if values else None,
        "status": status
    }

with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as server:
    server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    server.bind((HOST, PORT))
    server.listen(1)

    print(f"[SERVER] Listening on {HOST}:{PORT}")

    conn, addr = server.accept()
    with conn:
        raw = conn.recv(65536)
        start = time.perf_counter()

        payload = json.loads(raw.decode())
        mode = payload.get("mode", "stats")
        values = payload.get("values", [])

        print(f"[SERVER] Connected by {addr}")
        print(f"[SERVER] Mode: {mode}")
        print(f"[SERVER] Received {len(values)} values")
        print(f"[SERVER] Values: {values}")

        if mode == "stats":
            result = handle_stats(values)
        elif mode == "anomaly":
            threshold = payload.get("threshold", 90)
            result = handle_anomaly(values, threshold)
            result["application"] = payload.get(
                "application",
                "V2X latency anomaly detection"
            )
        else:
            result = {"error": f"Unsupported mode: {mode}"}

        result["server_processing_ms"] = round(
            (time.perf_counter() - start) * 1000, 4
        )

        print(f"[SERVER] Result: {result}")
        conn.sendall(json.dumps(result).encode())
        print("[SERVER] Result sent back to client.")
