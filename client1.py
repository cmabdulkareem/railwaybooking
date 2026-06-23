import socket

client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

client.connect(("localhost", 8080))

while True:
    msg1 = input("Client 1: ")
    client.send(msg1.encode())

    reply = client.recv(1024).decode()
    print("Client 2: ", reply)