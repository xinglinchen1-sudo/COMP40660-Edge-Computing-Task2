# Assignment 2: Edge Computing

COMP40660 Advances in Wireless Networking  
Spring 2026

## Group Members

1. Hong Yu, Student ID: 25247944
2. Xinglin Chen, Student ID: 25217703
3. Yuang Chen, Student ID: 25206966

## Project Overview

This project demonstrates a lightweight edge computing platform using Docker containers. The project includes basic Docker container deployment, Nginx web service deployment, Docker networking, socket based inter container communication, and computation offloading scenarios.

All experiments were conducted on an Ubuntu virtual machine with Docker installed.

## Repository and Image Links

Task 1 Docker Hub image:  
https://hub.docker.com/r/awn100/group-ubuntu

Task 2 source code repository:  
https://github.com/xinglinchen1-sudo/COMP40660-Edge-Computing-Task2

## Task 1: Docker Virtualization

The following Docker virtualization tasks were completed:

1. Created a Docker environment on an Ubuntu virtual machine.
2. Verified Docker installation using `docker --version` and `docker ps`.
3. Ran multiple standard Docker images:
   - `hello-world`
   - `BusyBox`
   - `Nginx`
4. Built and deployed a custom Nginx web server.
5. Created a custom HTML page including all group member names.
6. Accessed the custom Nginx web page through `localhost:8080`.
7. Started and customized an Ubuntu container.
8. Installed the `nano` package inside the Ubuntu container.
9. Created a directory named `group` inside the container.
10. Created `members.txt` containing all group member names.
11. Committed the customized Ubuntu container as a Docker image.
12. Pushed the image to Docker Hub.

### Useful Task 1 Commands

```bash
docker run hello-world
docker run busybox echo "BusyBox container is running"
docker run -d -p 8080:80 --name mynginx nginx

docker ps
docker ps -a
docker images

docker run -it --name group_ubuntu ubuntu:latest bash
apt update
apt install nano -y
mkdir group
echo "Hong Yu, Xinglin Chen, Yuang Chen" > group/members.txt
cat group/members.txt

docker commit group_ubuntu awn100/group-ubuntu:latest
docker login
docker push awn100/group-ubuntu:latest
```

## Task 2: Docker Networking and Offloading

### 1. Bridge Network Connectivity

Three Alpine containers were deployed on Docker's default bridge network:

- `alpine1`
- `alpine2`
- `alpine3`

The containers were inspected and tested using ping commands. All containers communicated successfully with 0 percent packet loss.

```bash
docker run -dit --name alpine1 alpine ash
docker run -dit --name alpine2 alpine ash
docker run -dit --name alpine3 alpine ash

docker inspect alpine1
docker inspect alpine2
docker inspect alpine3

docker exec alpine1 ping -c 4 172.17.0.3
docker exec alpine1 ping -c 4 172.17.0.4
```

### 2. IPC Using Socket Communication

Two Ubuntu based containers were created for socket based communication:

- IPC Server
- IPC Client

A user defined Docker network was used:

```txt
my_socket_ipc_network
```

The IPC server listened on TCP port 9898. The client sent data to the server, and the server returned the processed results to the client.

### Task 2 Code Structure

```txt
server/
  Dockerfile
  ipc_server.py

client/
  Dockerfile
  ipc_client.py
  ipc_client_anomaly.py
```

### Build Task 2 Images

From the Task 2 code repository root:

```bash
docker build -t my_ipc_server ./server
docker build -t my_ipc_client ./client
```

### Create Docker Network

```bash
docker network create my_socket_ipc_network
```

### Run Statistical Offloading Scenario

Start the server:

```bash
docker run --rm -e PYTHONUNBUFFERED=1 --network my_socket_ipc_network --name ipc_server_dns_name my_ipc_server
```

In another terminal, run the client:

```bash
docker run --rm --network my_socket_ipc_network my_ipc_client
```

### Run V2X Anomaly Detection Scenario

Start the server:

```bash
docker run --rm -e PYTHONUNBUFFERED=1 --network my_socket_ipc_network --name ipc_server_dns_name my_ipc_server
```

In another terminal, run the anomaly detection client:

```bash
docker run --rm --network my_socket_ipc_network my_ipc_client python3 ipc_client_anomaly.py
```

## Statistical Offloading Scenario

In this scenario, the client sent 50 numerical parameters to the server. The server computed the mean, median, standard deviation, and server side processing time, then returned the results to the client.

Observed results:

- Number of parameters: 50
- Mean: 35.74
- Median: 33.5
- Standard deviation: 13.9449
- Server processing time: 0.2863 ms
- End to end offloading time: 8.6669 ms

## Future Application: V2X Latency Anomaly Detection

A V2X latency anomaly detection scenario was implemented as a future network application. The client sent 60 latency samples to the server. The server detected latency anomalies and returned the analysis result.

Observed results:

- Number of latency samples: 60
- Anomaly count: 6
- Anomaly ratio: 0.1
- Maximum latency: 120 ms
- Status: ALERT
- Server processing time: 0.1001 ms
- End to end offloading time: 0.5938 ms

## Performance Summary

1. Statistical offloading:
   - Server processing time: 0.2863 ms
   - End to end offloading time: 8.6669 ms

2. V2X anomaly detection:
   - Server processing time: 0.1001 ms
   - End to end offloading time: 0.5938 ms

## Cleanup Commands

```bash
docker rm -f alpine1 alpine2 alpine3
docker rm -f ipc_server_dns_name

docker network rm my_socket_ipc_network

docker rmi my_ipc_server
docker rmi my_ipc_client
docker rmi awn100/group-ubuntu:latest
```

## Notes

1. All experiments were conducted on an Ubuntu virtual machine.
2. The customized Ubuntu image for Task 1 is available on Docker Hub.
3. The Task 2 Dockerfiles and Python scripts are available in the GitHub source code repository.
4. The design document, presentation video, and README file should be submitted separately.
