FROM ubuntu:22.04

ENV DEBIAN_FRONTEND=noninteractive
WORKDIR /app

RUN apt-get update && apt-get install -y python3 iputils-ping && rm -rf /var/lib/apt/lists/*

COPY ipc_client.py .
COPY ipc_client_anomaly.py .

CMD ["python3", "ipc_client.py"]
