"""
You are required to implement a simple UDP-based network applicaƟon
in Python using the socket module. The task involves creaƟng two
programs: a UDP Client and a UDP Server. The Client should create a UDP
socket, bind it to the local IP address 0.0.0.0 and port 12345, define the
message "Advanced Programming Course!", and send this message to a
UDP Server at IP address 127.0.0.1 and port 54321, prinƟng a
confirmaƟon “Messages Sent Successfully” once the message is sent. The
Server should create a UDP socket, bind it to 127.0.0.1 on port 54321,
wait to receive a message (buffer size 1024 bytes), and print the sender’s
IP and port along with the message content upon receiving.
"""
import socket
import time
def UDP_Client():
    client_socket = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    
    client_socket.bind(('0.0.0.0',12345))
    
    massage= "Advanced Programming Course!"
    server_address = ('127.0.0.1',54321)
    client_socket.sendto(massage.encode('utf-8'), server_address)
    print("Messages Sent Successfully")
    
    client_socket.close()
    
    
    
    
def udp_server():
   
    server_socket = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    
    
    server_address = ('127.0.0.1', 54321)
    server_socket.bind(server_address)
    print("UDP Server is up and listening on 127.0.0.1:54321")
    
    while True:
    
        print("Waiting for a message...")
        data, client_address = server_socket.recvfrom(1024)  
        
       
        print(f"Received message from {client_address[0]}:{client_address[1]}")
        print(f"Message: {data.decode('utf-8')}")
        
        break
    
    
    

  


if __name__ == "__main__":
    import threading

    server_thread = threading.Thread(target=udp_server)
    server_thread.start()

    time.sleep(1)  

    UDP_Client()
