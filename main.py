import socket

host = "example.com"
port = 80

s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
s.settimeout(1)

result = s.connect_ex((host, port))

if result == 0:
    print("Port is OPEN")
else:
    print("Port is CLOSED")

s.close()
