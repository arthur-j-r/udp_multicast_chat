import sys
import socket
ip_machine = socket.gethostbyname(socket.gethostname())
print(f"IP address of the machine: {ip_machine}")