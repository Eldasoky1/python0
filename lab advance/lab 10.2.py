import socket
import time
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

