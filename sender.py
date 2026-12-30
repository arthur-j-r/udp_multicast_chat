import socket
my_socket = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
IP_MULTICAST_TTL = 1
my_socket.setsockopt(socket.IPPROTO_IP, socket.IP_MULTICAST_TTL, IP_MULTICAST_TTL)
my_socket.setsockopt(socket.IPPROTO_IP, socket.IP_MULTICAST_IF, socket.inet_aton('192.168.2.34'))
try:
    while True:
        input_data = input("Enter the message to send: ")
        if input_data.lower() == 'exit':
            break
        input_bytes = input_data.encode('utf-8')
        my_socket.sendto(input_bytes, ('239.1.2.3', 5000))
except OSError as e:
    print(f"Socket error: {e}")
except KeyboardInterrupt:
    print("\nSender terminated by user.")
except Exception as e:
    print(f"An unexpected error occurred: {e}")
finally:
    my_socket.close()

    