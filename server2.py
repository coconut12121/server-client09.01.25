import socket
import os
PORT = 5123
HOST = "127.0.0.1"
server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server_socket.bind((HOST, PORT))
server_socket.listen()

def receive_file(conn, file, size,leftover):
    remaining = size
    with open(file, "wb") as f:
        if leftover:
            f.write(leftover)
            remaining -= len(leftover)
    with open(file, "ab") as f:
        while remaining > 0:
            chunk = conn.recv(min(1024, remaining))
            if not chunk:
                raise ConnectionError("connection closed before file complete")
            f.write(chunk)
            remaining -= len(chunk)

def recv_header(conn):
    buffer = b""
    while b"\n" not in buffer:
        part = conn.recv(1024)
        buffer += part

    header_bytes, leftover = buffer.split(b"\n", 1)  
    header = header_bytes.decode().strip()
    return header, leftover            

print("Server is listening...")
conn, addr = server_socket.accept()
while True:
    header, leftover = recv_header(conn)  
    parts = header.split()
    filename = parts[0]
    size = int(parts[1])    
    server_folder = r"C:\Users\Ivri Kazzaz\OneDrive\Desktop\ServerStorage"
    if not os.path.exists(server_folder): 
        os.mkdir(server_folder)
    full_path = server_folder + "\\" + filename
    receive_file(conn, full_path, size, leftover)
