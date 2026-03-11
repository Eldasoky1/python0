from multipledispatch import dispatch
from abc import ABC, abstractmethod
import time
import mysql.connector
from mysql.connector import Error
import bcrypt
from uuid import uuid4
import os
from tkinter import Tk, filedialog
from PIL import Image
import pickle
from threading import Thread
import io
import socket
from datetime import datetime


class DatabaseConnection:
    _instance = None
    connection = None
    
    def __new__(cls):
        if not cls._instance:
            cls._instance = super().__new__(cls)
            try:
                
                cls.connection = mysql.connector.connect(host="localhost",user="root",password="FbClone@1234",database="facebook_clone")
                print("Database connection established")
                cls.cursor = cls.connection.cursor(buffered=True)
            except Error as e:
                print(f"Connection failed: {e}")
                raise
        return cls._instance

class BaseModel:
    def __init__(self):
        db = DatabaseConnection()
        self.conn = db.connection
        self.cursor = db.cursor  # Now this will work

# class DatabaseConnection:
class interaction(ABC): 
    @abstractmethod
    def like(self,user):
        pass
    @abstractmethod
    def comment(self,user,content):
        pass
def select_image():
    """Simple function to let user pick an image file"""
    # Create a hidden window only if one doesn't exist
    root = Tk()
    root.withdraw()  # Hide the main window
    root.attributes('-topmost', True)  # Bring dialog to front
    
    # Open file explorer dialog
    file_path = filedialog.askopenfilename(
        title="Select an Image",
        filetypes=[("Image Files", "*.jpg *.jpeg *.png *.bmp *.gif")]
    )
    
    # Properly destroy the root window
    root.destroy()
    
    if file_path:
        print(f"You selected: {file_path}")
        return file_path
    else:
        print("No file selected")
        return None


class user(BaseModel):
    def __init__(self):
        super().__init__()
        self.user_id = None  # Initialize user_id
        self.name = ""
        self.email = ""
        self.password_hash = ""
        self.profile_picture = ""
        self.bio = ""
        self.friends_list = []
        self.pending_requests = []
    def login(self):
        self.email = input("Enter your email: ")
        plaintext_password = input("Enter your password: ").encode()

        try:
            self.cursor.execute("SELECT user_id, name, password_hash FROM users WHERE email = %s", (self.email,))
            result = self.cursor.fetchone()

            if result:
                stored_user_id, stored_name, stored_hash = result
                if bcrypt.checkpw(plaintext_password, stored_hash.encode()):
                    self.user_id = stored_user_id
                    self.name = stored_name
                    print(f"Welcome back, {self.name}!")
                    return True
                else:
                    print("Invalid email or password.")
                    return False
            else:
                print("Invalid email or password.")
                return False
        except Error as e:
            print(f"Error during login: {e}")
            return False
    def create_profile(self):
        self.user_id = str(uuid4())
        self.name = input("Enter your name: ")
        self.email = input("Enter your email: ")
        self.password_hash = input("Enter your password: ")
        self.profile_picture = select_image()
        self.bio = input("Enter your bio: ")
        hashed_pw = bcrypt.hashpw(self.password_hash.encode(), bcrypt.gensalt())
        
        try:
            while self.cursor.nextset(): pass
            
            self.cursor.execute("INSERT INTO users (user_id, name, email, password_hash, profile_picture, bio) VALUES (%s, %s, %s, %s, %s, %s)", (self.user_id, self.name, self.email, hashed_pw, self.profile_picture, self.bio))
            self.conn.commit()
            return self.user_id
        except Error as e:
            print(f"Error creating user: {e}")
            return None
    def change_password(self):
        new_password = input("Enter your new password: ")
        hashed_pw = bcrypt.hashpw(new_password.encode(), bcrypt.gensalt())
        self.cursor.execute("UPDATE users SET password_hash = %s WHERE user_id = %s", (hashed_pw, self.user_id))
        self.conn.commit()
    @dispatch(str,str,str,)
    def update_profile(self, name, profile_picture, bio):
        self.cursor.execute("UPDATE users SET name = %s, password_hash = %s, profile_picture = %s, bio = %s WHERE user_id = %s", (name, profile_picture, bio, self.user_id))
        self.conn.commit()
    @dispatch(str)
    def update_profile(self,change):
        try:
            changeinput = input("what do you want to change: ")
            if changeinput == "name":
                self.cursor.execute("UPDATE users SET name = %s WHERE user_id = %s", (change, self.user_id))
                self.conn.commit()
            elif changeinput=="password":
                self.cursor.execute("UPDATE users SET password_hash = %s WHERE user_id = %s", (change, self.user_id))
                self.conn.commit()
            elif changeinput=="bio":
                self.cursor.execute("UPDATE users SET bio = %s WHERE user_id = %s", (change, self.user_id))
                self.conn.commit()
        except Error as e:
            print(f"Error updating user profile: {e}")
            return False
    @dispatch(bytes)
    def   update_profile(self):
        try:
            change = select_image()
            self.cursor.execute("UPDATE users SET profile_picture = %s WHERE user_id = %s", (change, self.user_id))
            self.conn.commit()
            print("Profile picture updated successfully.")
        except Error as e:
            print(f"Error updating user profile picture: {e}")
            return False
    def remove_friend(self, friend_name):
        try:
            if friend_name in self.cursor.execute("SELECT name FROM users WHERE user_id = %s", (self.user_id,)):
                self.cursor.execute("DELETE FROM friends WHERE user_id = %s AND friend_name = %s", (self.user_id, friend_name))
                self.conn.commit()
                print("He is not your friend now :( )")
            else:
                print("We cannot find the friend")
        except Error as e:
            print(f"Error removing friend: {e}")
            return False
    def get_user_info(self):
        if not self.user_id:
            print("User not initialized!")
            return None
        
        try:
            
            
            self.cursor.execute("""
                SELECT user_id, name, email, profile_picture, bio 
                FROM users 
                WHERE user_id = %s
                """, (self.user_id,))
            
            user_data = self.cursor.fetchone()
            
            if user_data:
                # Display the profile information
                print("\n=== Profile Information ===")
                print(f"User ID: {user_data[0]}")
                print(f"Name: {user_data[1]}")
                print(f"Email: {user_data[2]}")
                print(f"Bio: {user_data[4]}")
                if user_data[3]:  # profile_picture field
                    try:
                        img = Image.open(user_data[3])
                        img.show()  # Opens in default image viewer
                    except Exception as e:
                        print(f"\nCould not display profile picture: {e}")
        except Error as e:
            print(f"Error fetching user info: {e}")
            return None
            
   
class Message(BaseModel):
    def __init__(self):
        super().__init__()
        self.message_id = None
        self.sender_id = None
        self.receiver_id = None
        self.content = ""
        self.status = "sent"
        self.socket = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        self.server_address = (os.getenv('CHAT_SERVER_IP', '127.0.0.1'), int(os.getenv('CHAT_SERVER_PORT', '9999')))  # Server address
        
    @dispatch(str, str)
    def send_Message(self, sender, receiver):
        """Send text message"""
        self.sender_id = self.__get_id(sender)
        if self.sender_id is None:
            print("Sender not found.")
            return False
            
        self.receiver_id = self.__get_id(receiver)
        if self.receiver_id is None:
            print("Receiver not found.")
            return False

        self.message_id = str(uuid4())
        self.content = input("Enter your message: ")
        
        # Create message package
        message_package = {
            'type': 'text',
            'message_id': self.message_id,
            'sender_id': self.sender_id,
            'receiver_id': self.receiver_id,
            'content': str(self.content),
            'status': str(self.status),
            'timestamp': datetime.now().isoformat()
        }
        
        # Send via UDP
        try:
            self.socket.sendto(pickle.dumps(message_package), self.server_address)
            print(f"Message sent to {receiver}")
            
            # Also store in database
            self._store_message_in_db()
            return True
        except Exception as e:
            print(f"Error sending message: {e}")
            return False
            
    @dispatch(str, str, str)
    def send_Message(self, sender, receiver, image_path):
        """Send image message"""
        self.sender_id = self.__get_id(sender)
        if self.sender_id is None:
            print("Sender not found.")
            return False
            
        self.receiver_id = self.__get_id(receiver)
        if self.receiver_id is None:
            print("Receiver not found.")
            return False

        self.message_id = str(uuid4())
        
        try:
            # Open and resize image to reasonable dimensions
            with Image.open(image_path) as img:
                img.thumbnail((800, 800))  # Resize while maintaining aspect ratio
                
                # Convert image to bytes
                img_byte_arr = io.BytesIO()
                img.save(img_byte_arr, format=img.format)
                img_bytes = img_byte_arr.getvalue()
                
                # Create message package
                message_package = {
                    'type': 'image',
                    'message_id': self.message_id,
                    'sender_id': self.sender_id,
                    'receiver_id': self.receiver_id,
                    'content': img_bytes,
                    'image_format': img.format.lower(),
                    'status': self.status,
                    'timestamp': datetime.now().isoformat()
                }
                
                # Send via UDP
                self.socket.sendto(pickle.dumps(message_package), self.server_address)
                print(f"Image message sent to {receiver}")
                
                # Store reference in database
                self.content = f"Image: {os.path.basename(image_path)}"
                self._store_message_in_db()
                return True
        except Exception as e:
            print(f"Error sending image: {e}")
            return False
            
    def _store_message_in_db(self):
        """Store message reference in database"""
        try:
            self.cursor.execute(
                "INSERT INTO messages (message_id, sender_id, receiver_id, content, status) VALUES (%s, %s, %s, %s, %s)",
                (self.message_id, self.sender_id, self.receiver_id, self.content, self.status)
            )
            self.conn.commit()
        except Error as e:
            print(f"Error storing message in database: {e}")
        
        
    def delete_Message(self, current_user_name: str, friend_name: str):
        current_user_id = self.__get_id(current_user_name)
        friend_user_id = self.__get_id(friend_name)
        
        if not current_user_id:
            print(f"Error: User '{current_user_name}' not found")
            return
        if not friend_user_id:
            print(f"Error: User '{friend_name}' not found")
            return
        # Get conversation
        messages = Message.get_conversation(current_user_name, friend_name)
        if not messages:
            print("No messages found in this conversation")
            return

        # Display messages with ownership
        print(f"\nConversation between {current_user_name} and {friend_name}:")
        for idx, msg in enumerate(messages, 1):
            sender = "You" if msg[1] == current_user_id else friend_name
            print(f"{idx}. {sender}: {msg[3]}")  # msg[3] is content

        # Handle deletion
        try:
            choice = int(input("\nDelete which message? (0 to cancel): "))
            if 1 <= choice <= len(messages):
                message_id = messages[choice-1][0]
                actual_sender_id = messages[choice-1][1]

                # Validate message ownership
                if actual_sender_id != current_user_id:
                    print("Error: You can only delete your own messages")
                    return

                self.cursor.execute("DELETE FROM messages WHERE message_id = %s", (message_id,))
                self.conn.commit()
                print("Message deleted successfully")
        except ValueError:
            print("Invalid input: Please enter a number")
    @classmethod
    def get_conversation(cls, current_user: str, other_user: str):
        current_user_id = cls.__get_id(current_user)
        if not current_user_id:
            return []
        other_user_id = cls.__get_id(other_user)
        if not other_user_id:
            return []

        try:
        # Get cursor from DatabaseConnection
            db = DatabaseConnection()
            cursor = db.cursor
            cursor.execute("SELECT message_id, sender_id, receiver_id, content, created_at FROM messages WHERE (sender_id = %s AND receiver_id = %s)OR (sender_id = %s AND receiver_id = %s)ORDER BY created_at",(current_user_id, other_user_id, other_user_id, current_user_id))
            return cursor.fetchall()
        except Error as e:
            print(f"Database error: {e}")
            return []
    def mark_as_read (self):
        self.cursor.execute("UPDATE messages SET status = 'read' WHERE message_id = %s", (self.message_id,))
        self.conn.commit()
        print("Message marked as read")
    @staticmethod
    def __get_id(name):
        db = DatabaseConnection()
        cursor = db.cursor
         # Get cursor from DatabaseConnection
        try:
            cursor.execute("SELECT user_id FROM users WHERE name = %s", (name,))
            result = cursor.fetchone()
            return result[0] if result else None
        except Error as e:
            print(f"Error fetching user ID: {e}")
            return None
class Notification(BaseModel):

    def __init__(self):
        super().__init__()
        self.notification_id = None
        self.user_id = None
        self.user = ""
        self.type = ""
        self.content = ""
        self.status = "unread"
    
    def send_notification(self, user_id, type, message):
        try:
            self.notification_id = str(uuid4())
            self.user_id = user_id
            self.type = type
            self.content = message
            
            self.cursor.execute("SELECT name FROM users WHERE user_id = %s", (user_id,))
            result = self.cursor.fetchone()
            
            if not result:
                print("User not found.")
                return False
                
            self.user = result[0]
            
            self.cursor.execute(
                "INSERT INTO notifications (notification_id, user_id, type, message, status) "
                "VALUES (%s, %s, %s, %s, %s)",
                (self.notification_id, self.user_id, self.type, self.content, self.status)
            )
            self.conn.commit()
            print(f"Notification sent successfully to user {self.user_id}")
            return True
        except Error as e:
            print(f"Error sending notification: {e}")
            return False
        
    def get_notifications(self, user_id=None):
        target_user_id = user_id if user_id is not None else self.user_id
        if not target_user_id:
            print("No user ID specified")
            return []
            
        self.cursor.execute("SELECT * FROM notifications WHERE user_id = %s", (target_user_id,))
        notifications = self.cursor.fetchall()
        for notification in notifications:
            print(f"Notification ID: {notification[0]}, Type: {notification[2]}, Message: {notification[3]}, Status: {notification[4]}")
        return notifications
        
    def mark_as_read(self, notification_id=None):
        target_notification_id = notification_id if notification_id is not None else self.notification_id
        if not target_notification_id:
            print("No notification ID specified")
            return False
            
        self.cursor.execute(
            "UPDATE notifications SET status = 'read' WHERE notification_id = %s", 
            (target_notification_id,)
        )
        self.conn.commit()
        print("Notification marked as read")
        return True
        
    def delete_notification(self, notification_id=None):
        target_notification_id = notification_id if notification_id is not None else self.notification_id
        if not target_notification_id:
            print("No notification ID specified")
            return False
            
        self.cursor.execute(
            "DELETE FROM notifications WHERE notification_id = %s", 
            (target_notification_id,)
        )
        self.conn.commit()
        print("Notification deleted")
        return True

class Post(interaction,BaseModel):
    def __init__(self):
        super().__init__()
        self.user=None
        self.content=""
        self.post_id=None
        self.likes=[]
        self.comments=[]

    def create_text_post(self,user,content):
        self.user=user
        self.content=content
        self.post_id=str(uuid4())
        notification=Notification()
        notification.send_notification(self.user.user_id,"post",self.content)
        self.cursor.execute("INSERT INTO posts (post_id, user_id, content) VALUES (%s, %s, %s)", (self.post_id, self.user.user_id, self.content))
        self.conn.commit()
        print(f"Post created by {self.user.name}")
    def create_image_post(self,user,content):
        self.user=user
        self.content=content
        self.post_id=str(uuid4())
        notification=Notification()
        notification.send_notification(self.user.user_id,"post",self.content)
        self.cursor.execute("INSERT INTO posts (post_id, user_id, content) VALUES (%s, %s, %s)", (self.post_id, self.user.user_id, self.content))
        self.conn.commit()
        print(f"Post created by {self.user.name}")
    def delete_post(self):
        try:
            
            confirm = input(f"Are you sure you want to delete post {self.post_id}? [y/N]: ")
            if confirm.lower() != 'y':
                print("Deletion cancelled")
                return False
                
            
            self.cursor.execute("DELETE FROM posts WHERE post_id = %s", (self.post_id,))
            
            if self.cursor.rowcount == 1:
                self.conn.commit()
                print("Post deleted successfully")
                return True
            else:
                print("Post not found")
                self.conn.rollback()
                return False
                
        except Error as e:
            print(f"Error deleting post: {e}")
            self.conn.rollback()
            return False
    def edit_post(self,content):
        self.content=content
        self.cursor.execute("UPDATE posts SET content = %s WHERE post_id = %s", (self.content, self.post_id))
        self.conn.commit()
    def like(self,user):
        if user not in self.likes:
            self.likes.append(user)
            self.cursor.execute("INSERT INTO post_likes (post_id, user_id) VALUES (%s, %s)", (self.post_id, user.user_id))
            self.conn.commit()
            print(f"{user.name} liked the post.")
        else:
            print(f"{user.name} already liked the post.")
    def comment(self, user, content):
        comment_id = str(uuid4())  # Generate a new UUID for the comment
        self.comments.append(content)
        self.cursor.execute("INSERT INTO comments (comment_id, post_id, user_id, content) VALUES (%s, %s, %s, %s)", (comment_id, self.post_id, user.user_id, content))
        self.conn.commit()
        print(f"Comment added by {user.name}")

    def get_post(self):
        try:
            self.cursor.execute("SELECT * FROM posts WHERE post_id= %s", (self.post_id,))
            post = self.cursor.fetchone()
            self.cursor.execute("SELECT name FROM users WHERE user_id= %s", (post[1],))
            user = self.cursor.fetchone()
            if post:
                print(f"\nPost ID: {post[0]}")
                print(f"Author: {user[0]}")
                print(f"Content: {post[2]}")
                print(f"Posted at: {post[3]}")
                return True
            print("Post not found")
            return False
        except Error as e:
            print(f"Error fetching post: {e}")
            return False

    def delete_post(self):
        try:
            if not self.get_post():  # Show post before deletion
                return False
                
            confirm = input("Confirm deletion? [y/N]: ").lower()
            if confirm != 'y':
                return False
                
            self.cursor.execute("DELETE FROM posts WHERE post_id = %s", (self.post_id,))
            self.conn.commit()
            self._is_deleted = True
            print("Post and all associated data deleted successfully")
            return True
        except Error as e:
            print(f"Deletion failed: {e}")
            self.conn.rollback()
            return False
    def get_comments(self):
        return self.cursor.execute("SELECT * FROM comments WHERE post_id = %s", (self.post_id,))
    def get_likes(self):
        return self.cursor.execute("SELECT * FROM post_likes WHERE post_id = %s", (self.post_id,))
    def get_posts(self):
        return self.cursor.execute("SELECT * FROM posts WHERE user_id = %s", (self.user.user_id,))


class Comment(interaction,BaseModel):
    def __init__(self,post_id=None):
        super().__init__()
        self.user=None
        self.content=""
        self.comment_id=str(uuid4())
        self.likes=[]
        self.post_id=post_id
    def comment(self,user,content,post_id=None):
        try:
            if not post_id:
                print("Post ID is required to comment.")
                return False
            self.post_id=post_id
            self.user=user
            self.content=content
            self.cursor.execute("INSERT INTO comments (comment_id,post_id, user_id, content,created_at) VALUES (%s, %s, %s, %s, NOW())", (self.comment_id, self.post_id, user.user_id, self.content))
            self.conn.commit()
            print(f"Comment added by {self.user.name}")
            return True
        except Error as e:
            print(f"Error creating comment: {e}")
            return False
    def delete_comment(self):
        self.cursor.execute("DELETE FROM comments WHERE comment_id = %s", (self.comment_id,))
        self.conn.commit()
        print(f"Comment with ID {self.comment_id} deleted.")
    def edit_comment(self,content):
        self.content=content
        self.cursor.execute("UPDATE comments SET content = %s WHERE comment_id = %s", (self.content, self.comment_id))
        self.conn.commit()
    def like(self,user):
        if user not in self.likes:
            self.likes.append(user)
            self.cursor.execute("INSERT INTO comment_likes (comment_id, user_id) VALUES (%s, %s)", (self.comment_id, user.user_id))
            self.conn.commit()
            print(f"{user.name} liked the comment.")
        else:
            print(f"{user.name} already liked the comment.")

class friend_request(user,BaseModel):
    def __init__(self,sender):
        super().__init__()
        self.request_id=None
        self.sender=sender
        self.sender_id=None
        self.receiver_id=None
        self.receiver=None
        self.status="pending"
    def send_request(self):
        try:
            receiver_name = input("Enter the name of the user you want to send a friend request to: ")
            self.cursor.execute("SELECT user_id FROM users WHERE name = %s", (receiver_name,))
            result = self.cursor.fetchone()
            if not result:
                print("User not found.")
                return False
            self.receiver_id = result[0]
            if self.sender_id == self.receiver_id:
                print("You cannot send a friend request to yourself.")
                return False
            if receiver_name in self.sender.friends_list:
                print("You are already friends with this user.")
                return False
            if receiver_name in self.sender.pending_requests:
                print("You have already sent a friend request to this user.")
                return False
            
            self.request_id = str(uuid4())
            notification=Notification()
            notification.send_notification(receiver_name,"friend_request","You have a new friend request from " + self.sender.name)
            self.cursor.execute("INSERT INTO friend_requests (request_id, sender_id, receiver_id, status) VALUES (%s, %s, %s, %s)", (self.request_id, self.sender.user_id, self.receiver_id, self.status))
            self.conn.commit()
            self.cursor.execute("SELECT name FROM users WHERE user_id = %s", (self.receiver_id,))
            result = self.cursor.fetchone()
            if not result:
                print("Receiver not found in database.")
                return False
            
            self.receiver = result[0]
            self.sender.pending_requests.append(self.receiver)
            print(f"Friend request sent from {self.sender.name} to {self.receiver}.")
        except Error as e:
            print(f"Error sending friend request: {e}")
            return False
    def accept_request(self,):
        if self.status!="pending":
            print("Request already been processed.")
            return False

        self.sender.pending_requests.remove(self.receiver)
        self.cursor.execute("DELETE FROM friend_requests WHERE request_id = %s", (self.request_id,))
        self.conn.commit()
        self.sender.friends_list.append(self.receiver)

        self.cursor.execute("INSERT INTO friends (user_id, friend_id) VALUES (%s, %s)", (self.sender.user_id, self.receiver_id))
        self.conn.commit()
        self.cursor.execute("INSERT INTO friends (user_id, friend_id) VALUES (%s, %s)", (self.receiver_id, self.sender.user_id))
        self.conn.commit()  
        self.cursor.execute("UPDATE friend_requests SET status = 'accepted' WHERE request_id = %s", (self.request_id,))
        self.conn.commit()
        self.status = "accepted"
        print(f"Friend request from {self.sender.name} to {self.receiver} accepted.")
    def cancel_request(self):
        if self.status!="pending":
            print("Request already been processed.")
            return False
        else:
            self.cursor.execute("DELETE FROM friend_requests WHERE request_id = %s", (self.request_id,))
            self.conn.commit()
            self.status="cancelled"
            print(f"Friend request from {self.sender.name} to {self.receiver} cancelled.")
            return True
    def decline_request(self):
        if self.status!="pending":
            print("Request already been processed.")
            return False
        else:    
            self.cursor.execute("DELETE FROM friend_requests WHERE request_id = %s", (self.request_id,))
            self.conn.commit()
            self.status="declined"
            print(f"Friend request from {self.sender.name} to {self.receiver} declined.")
            return True
        
class Admin(user, Post, BaseModel):
    def __init__(self,):
        super().__init__()
        self.name=""
        self.ID=str(uuid4())
        self.role=""
        self.priviledge=""
        
      
    def BanUser(self,user_id):
        try:
            self.cursor.execute("SELECT * FROM users WHERE user_id = %s", (user_id,))
            user = self.cursor.fetchone()
            if user:
                self.cursor.execute("UPDATE users SET is_banned = TRUE WHERE user_id = %s", (user_id,))
                self.conn.commit()
                print(f"User with ID {user_id} has been banned.")
        except Error as e:
            print(f"Error banning user: {e}")
            return False
    def UnbanUser(self,user_id):
        self.cursor.execute("SELECT * FROM users WHERE user_id = %s", (user_id,))
        user = self.cursor.fetchone()
        if user:
            self.cursor.execute("UPDATE users SET is_banned = FALSE WHERE user_id = %s", (user_id,))
            self.conn.commit()
            print(f"User with ID {user_id} has been unbanned.")

    def delete_post(self,post_id):
        self.cursor.execute("SELECT * FROM posts WHERE post_id = %s", (post_id,))
        post = self.cursor.fetchone()
        if post:
            self.cursor.execute("DELETE FROM posts WHERE post_id = %s", (post_id,))
            self.conn.commit()
            print(f"Post with ID {post_id} has been deleted.")
        else:
            print(f"Post with ID {post_id} not found.")

    def manage_reports(self, report_id):
        #im not too sure how to implement this part and i feel like this will force us to overhaul the code so ill leave it for now
        pass

        
class Page(user):
    def __init__(self):
        super().__init__()
        self.page_id = None
        self.name = ""
        self.owner = None

    def create_page(self, name, owner):
        try:
            self.page_id = str(uuid4())
            self.name = name
            self.owner = owner
            self.cursor.execute("INSERT INTO pages (page_id, name, owner_id) VALUES (%s, %s, %s)", (self.page_id, self.name, self.owner.user_id))
            self.conn.commit()
        except Error as e:
            print(f"Error creating page: {e}")
            return False
    def follow_page(self, user):
        try:
            self.cursor.execute("select * from page_followers where page_id = %s and user_id = %s", (self.page_id, user.user_id))
            if self.cursor.fetchone():
                print("You are already following this page.")
                return False
            else:
                self.cursor.execute("INSERT INTO page_followers (page_id, user_id) VALUES (%s, %s)", (self.page_id, user.user_id))
                self.conn.commit()
                print(f"{user.name} is now following the page '{self.name}'")
                return True
        except Error as e:
            print(f"Error following page: {e}")
            return False
    def post_on_page(self, content):
        try:
            if not self.page_id:
                print("Page isnt there to post.")
                return False
            self.cursor.execute("INSERT INTO posts (post_id, user_id, content) VALUES (%s, %s, %s)", (str(uuid4()), self.owner.user_id, content))
            self.conn.commit()
            print(f"Post added to page '{self.name}' by {self.owner.name}")
        except Error as e:
            print(f"Error posting on page: {e}")
            return False
        
    def update_page_info(self, new_name=None):
        if new_name:
            self.name = new_name
            self.cursor.execute("UPDATE pages SET name = %s WHERE page_id = %s", (self.name, self.page_id))
            self.conn.commit()
            print(f"Page name updated to {self.name}")
        else:
            print("No changes made to the page.")
        
    def get_page_info(self):
        self.cursor.execute("SELECT * FROM pages WHERE page_id = %s", (self.page_id,))
        page_info = self.cursor.fetchone()
        if page_info:
            print(f"Page ID: {page_info[0]}")
            print(f"Page Name: {page_info[1]}")
            print(f"Owner ID: {page_info[2]}")
        else:
            print("Page not found.")

user1=user()
user1.create_profile()
user1.login()
user1.get_user_info()
message= Message()
typeofmessage= input("Enter the type of message you want to send: ")
if typeofmessage=="text":
    friend=input("Enter the name of the user you want to send a message to: ")
    message.send_Message(user1.name, friend)
elif typeofmessage=="image":
    friend=input("Enter the name of the user you want to send a message to: ")
    image_path=select_image()
    message.send_Message(user1.name, friend, image_path)
friend_request1=friend_request(user1)
friend_request1.send_request()
friend_request1.accept_request()
friend_request2=friend_request(user1)

friend_request2.send_request()
friend_request2.decline_request()
friend_request3=friend_request(user1)

friend_request3.send_request()
friend_request3.cancel_request()
post1=Post()
typeofpost=input("Enter the type of post you want to create: ")
if typeofpost=="text":
    post1.create_text_post(user1,"Hello World")
elif typeofpost=="image":
    image_path=select_image()
    post1.create_image_post(user1,image_path)
post1.like(user1)
post1.comment(user1,"Nice post!")
post1.get_post()
post1.get_comments()
post1.get_likes()
comment1=Comment()
comment1.comment(user1,"Nice post!",post1.post_id)
comment1.like(user1)
comment1.delete_comment()
notification1=Notification()
notification1.get_notifications()
notification1.mark_as_read()
admin=Admin()
admin.BanUser(user1.user_id)
page=Page()
page.create_page("My Page", user1)
page.follow_page(user1)
page.post_on_page("Hello World")
page.update_page_info("New Page Name")
page.get_page_info()