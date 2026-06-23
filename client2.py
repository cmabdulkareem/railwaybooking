import socket

client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

client.connect(("localhost", 8080))

while True:
    msg2 = input("Client 2: ")
    client.send(msg2.encode())

    reply = client.recv(1024).decode()
    print("Client 1: ", reply)