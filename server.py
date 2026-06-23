import socket

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

server.bind(("localhost", 8080))

server.listen(2)

print("Waiting for client 1...")
client1 , addr = server.accept()
print("Client 1 connected", addr)

print("Waiting for client 2...")
client2 , addr = server.accept()
print("Client 2 connected", addr)

while True:
    # receve from client 1
    msg1 = client1.recv(1024).decode()
    print("Client 1 says:", msg1)

    # forwarding to client 1
    client2.send(msg1.encode())

    # receve from client 2
    msg2 = client2.recv(1024).decode()
    print("Client 2 says:", msg2)

    # forwarding to client
    client1.send(msg2.encode())