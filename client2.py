import socket
import os
SERVER_IP = "127.0.0.1"
PORT = 5123
Client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
Client_socket.connect((SERVER_IP, PORT))

def send_file(sock, file_path):
    filename = os.path.basename(file_path)
    size = os.path.getsize(file_path)

    header = filename + " " + str(size) + "\n"
    sock.sendall(header.encode())

    f = open(file_path, "rb")
    while True:
        chunk = f.read(1024)
        if not chunk:
            break
        sock.sendall(chunk)
    f.close()

cont = True
while(cont):
    print("enter file")
    send_file(Client_socket, input())
    print("continue? yes/no")
    if(input() != "yes"):
        cont = False    