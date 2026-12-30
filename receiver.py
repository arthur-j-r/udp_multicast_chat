import socket
my_socket = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
port = 5000
multicast_group = '239.1.2.3'
my_socket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
my_socket.bind(('0.0.0.0', port))
print(socket.inet_aton(multicast_group))