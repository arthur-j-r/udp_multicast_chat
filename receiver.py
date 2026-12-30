import socket
import sys
my_socket = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
port = int(sys.argv[1]) if len(sys.argv) > 1 else 5000
multicast_group = sys.argv[2] if len(sys.argv) > 2 else '239.1.2.3'
my_socket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
my_socket.bind(('0.0.0.0', port))
value = socket.inet_aton(multicast_group) + socket.inet_aton('0.0.0.0')
my_socket.setsockopt(socket.IPPROTO_IP, socket.IP_ADD_MEMBERSHIP,value)
try:
    while True:    
        data_byte,addr = my_socket.recvfrom(4096)
        data = data_byte.decode('utf-8')
        print(f"Received message: {data} from {addr[0]}:{addr[1]}")
except OSError as e:
    print(f"Socket error: {e}")
except KeyboardInterrupt:
    print("\nReceiver terminated by user.")
except Exception as e:
    print(f"An unexpected error occurred: {e}")
finally:
    my_socket.close()