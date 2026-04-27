FROM ubuntu:22.04

ENV DEBIAN_FRONTEND=noninteractive
WORKDIR /app

RUN apt-get update && apt-get install -y python3 iputils-ping && rm -rf /var/lib/apt/lists/*

COPY ipc_server.py .

CMD ["python3", "ipc_server.py"]
