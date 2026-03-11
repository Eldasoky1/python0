import socket
import pickle
import threading
import os
from datetime import datetime
from PIL import Image
import io

class MessageServer:
    def __init__(self):
        self.host = os.getenv('CHAT_SERVER_IP', '0.0.0.0')  # Listen on all interfaces
        self.port = int(os.getenv('CHAT_SERVER_PORT', '9999'))
        self.socket = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        self.socket.bind((self.host, self.port))
        self.clients = {}  # {user_id: last_seen_timestamp}
        self.running = True
        
        # Create directories for storage
        os.makedirs('received_images', exist_ok=True)
        os.makedirs('message_logs', exist_ok=True)
        
        print(f"Server started on {self.host}:{self.port}")

    def start(self):
        """Start the server in a new thread"""
        server_thread = threading.Thread(target=self._run_server)
        server_thread.daemon = True
        server_thread.start()

    def _run_server(self):
        """Main server loop to receive messages"""
        while self.running:
            try:
                data, addr = self.socket.recvfrom(65536)  # Increased buffer for images
                message = pickle.loads(data)
                
                # Update client activity
                self.clients[message['sender_id']] = datetime.now()
                
                # Process based on message type
                if message['type'] == 'text':
                    self._handle_text_message(message)
                elif message['type'] == 'image':
                    self._handle_image_message(message)
                    
            except Exception as e:
                print(f"Error receiving message: {e}")

    def _handle_text_message(self, message):
        """Process incoming text messages"""
        print(f"\n[{datetime.now()}] Text message from {message['sender_id']} to {message['receiver_id']}")
        print(f"Content: {message['content']}")
        
        # Store in message log
        self._log_message(message)
        
        # Forward to recipient if online (simple UDP forward)
        if message['receiver_id'] in self.clients:
            try:
                self.socket.sendto(pickle.dumps(message), self.clients[message['receiver_id']])
            except Exception as e:
                print(f"Error forwarding message: {e}")

    def _handle_image_message(self, message):
        """Process incoming image messages"""
        print(f"\n[{datetime.now()}] Image message from {message['sender_id']} to {message['receiver_id']}")
        
        try:
            # Save the image with timestamp
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            filename = f"received_images/{message['sender_id']}_{timestamp}.{message['image_format']}"
            
            with open(filename, 'wb') as f:
                f.write(message['content'])
                
            print(f"Image saved as {filename}")
            
            # Store reference in log
            message['content'] = f"Image: {filename}"
            self._log_message(message)
            
            # Forward to recipient if online
            if message['receiver_id'] in self.clients:
                try:
                    self.socket.sendto(pickle.dumps(message), self.clients[message['receiver_id']])
                except Exception as e:
                    print(f"Error forwarding image: {e}")
                    
        except Exception as e:
            print(f"Error handling image message: {e}")

    def _log_message(self, message):
        """Store message in log file"""
        try:
            log_entry = {
                'timestamp': datetime.now().isoformat(),
                'message_id': message['message_id'],
                'sender_id': message['sender_id'],
                'receiver_id': message['receiver_id'],
                'type': message['type'],
                'content': message['content'] if message['type'] == 'text' else f"Image: {message['content']}",
                'status': message['status']
            }
            
            log_file = f"message_logs/{datetime.now().strftime('%Y%m%d')}.log"
            with open(log_file, 'a') as f:
                f.write(str(log_entry) + '\n')
                
        except Exception as e:
            print(f"Error logging message: {e}")

    def stop(self):
        """Cleanly shutdown the server"""
        self.running = False
        self.socket.close()
        print("Server stopped")

if __name__ == "__main__":
    server = MessageServer()
    
    try:
        server.start()
        # Keep main thread alive
        while True:
            pass
    except KeyboardInterrupt:
        server.stop()