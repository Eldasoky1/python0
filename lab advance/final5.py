from multipledispatch import dispatch
from abc import ABC, abstractmethod 
import os
import shutil
from plyer import notification

class Data(ABC):
    def __init__(self, username, password, email):
        self.username = username
        self.password = password
        self.email = email

class User(Data):
    def __init__(self, username, password, email):
        super().__init__(username, password, email)
        self.__password = password
        self.__friends = []
        self.__posts = []
        self.__groups = []
        self.__friend_requests = []
        self.__group_requests = []
        self.__messages = {}
        self.__notifications = []
        self.__blocked_users = []
        self.__reported_users = []
        self.__reported_posts = []
        self.__reported_groups = []
        self.__reported_comments = []
        self.__reported_messages = []
        self.__image_posts = []
    
    def set_data(self):
        self.username = input("Enter your username: ")
        self.email = input("Enter your email: ")
        self.__password = input("Enter your password: ")
    
    def login(self, password, username):
        if self.__password == password and self.username == username:
            return f"Login successful, welcome {self.username}"
        else:
            return "Login failed, please check your username and password"
        
    def logout(self):
        return f"{self.username} logged out successfully"
    
    def get_friends(self):
        return self.__friends
        
    def get_posts(self):
        return self.__posts
        
    def get_groups(self):
        return self.__groups
        
    def get_friend_requests(self):
        return self.__friend_requests
        
    def get_group_requests(self):
        return self.__group_requests
        
    def get_messages(self):
        return self.__messages
        
    def get_notifications(self):
        return self.__notifications
        
    def get_blocked_users(self):
        return self.__blocked_users
        
    def get_reported_users(self):
        return self.__reported_users
        
    def get_reported_posts(self):
        return self.__reported_posts
        
    def get_reported_groups(self):
        return self.__reported_groups
        
    def get_reported_comments(self):
        return self.__reported_comments
        
    def get_reported_messages(self):
        return self.__reported_messages

class Friends(User):
    def __init__(self, username, password, email):
        super().__init__(username, password, email)
    
    def add_friend(self, friend_name):
        if friend_name not in self.get_friends():
            self.get_friends().append(friend_name)
            return f"You sent a friend request to {friend_name}"
        else:
            return f"{friend_name} is already your friend"
    
    def remove_friend(self, friend_name):
        if friend_name in self.get_friends():
            self.get_friends().remove(friend_name)
            return f"{friend_name} removed from your friends list"
        else:
            return f"{friend_name} is not your friend"
    
    def accept_friend(self, friend_name):
        if friend_name in self.get_friend_requests():
            self.get_friends().append(friend_name)
            self.get_friend_requests().remove(friend_name)
            return f"You accepted {friend_name}'s friend request"
        elif friend_name in self.get_friends():
            return f"{friend_name} is already your friend"
        else:
            return f"No friend request from {friend_name}"
        
    def reject_friend(self, friend_name):
        if friend_name in self.get_friend_requests():
            self.get_friend_requests().remove(friend_name)
            return f"You rejected {friend_name}'s friend request"
        else:
            return f"No friend request from {friend_name}"

class Groups(User):
    def __init__(self, username, password, email):
        super().__init__(username, password, email)
    
    def create_group(self, group_name):
        if group_name not in self.get_groups():
            self.get_groups().append(group_name)
            return f"You created a group {group_name}"
        else:
            return f"{group_name} is already your group"
    
    def join_group(self, group_name):
        if group_name not in self.get_groups():
            self.get_groups().append(group_name)
            return f"You joined the group {group_name}"
        else:
            return f"{group_name} is already your group"
    
    def leave_group(self, group_name):
        if group_name in self.get_groups():
            self.get_groups().remove(group_name)
            return f"You left the group {group_name}"
        else:
            return f"{group_name} is not your group"

class Posts(User):
    def __init__(self, username, password, email):
        super().__init__(username, password, email)
        self.__image_posts = []
    
    def create_post(self, post_content):
        if isinstance(post_content, str):
            if post_content not in self.get_posts():
                self.get_posts().append(post_content)
                return f"You created a post: {post_content}"
        else:
            image_path = input("Enter the path of your image: ")
            if not os.path.isfile(image_path):
                return "Invalid image path"
            save_dir = "upload_images"
            if not os.path.exists(save_dir):
                os.makedirs(save_dir)
            image_name = os.path.basename(image_path)
            save_path = os.path.join(save_dir, image_name)
            shutil.copy(image_path, save_path)
            self.__image_posts.append(save_path)
            return f"Image uploaded successfully to {save_path}"
    
    def delete_post(self, post_content):
        if post_content in self.get_posts():
            self.get_posts().remove(post_content)
            return f"You deleted the post: {post_content}"
        else:
            return f"Post not found"
            
    def add_post_to_group(self, group_name, post_content):
        if group_name in self.get_groups():
            if isinstance(post_content, str):
                self.get_posts().append(f"Group {group_name}: {post_content}")
                return f"Post added to group {group_name}"
        else:
            image_path = input("Enter the path of your image: ")
            if not os.path.isfile(image_path):
                return "Invalid image path"
            save_dir = "upload_images"
            if not os.path.exists(save_dir):
                os.makedirs(save_dir)
            image_name = os.path.basename(image_path)
            save_path = os.path.join(save_dir, image_name)
            shutil.copy(image_path, save_path)
            self.__image_posts.append(save_path)
            self.get_posts().append(f"Group {group_name}: {save_path}")
            return f"Image uploaded successfully to group {group_name}"
    
    def delete_post_from_group(self, group_name, post_content):
        if group_name in self.get_groups():
            post_to_remove = f"Group {group_name}: {post_content}"
            if post_to_remove in self.get_posts():
                self.get_posts().remove(post_to_remove)
                return f"Post {post_content} deleted from group {group_name}"
            else:
                return f"Post {post_content} not found in group {group_name}"
        else:
            return f"{group_name} is not your group"

class Comments(User):
    def __init__(self, username, password, email):
        super().__init__(username, password, email)
        self.__comments = {}
    
    def add_comment(self, post_id, comment):
        if isinstance(comment, str):
            if post_id not in self.__comments:
                self.__comments[post_id] = []
            self.__comments[post_id].append(comment)
            return f"Comment added to post {post_id}"
        else:
            image_path = input("Enter the path of your image: ")
            if not os.path.isfile(image_path):
                return "Invalid image path"
            save_dir = "upload_images"  
            if not os.path.exists(save_dir):
                os.makedirs(save_dir)
            image_name = os.path.basename(image_path)
            save_path = os.path.join(save_dir, image_name)
            shutil.copy(image_path, save_path)
            self.__comments[post_id].append(save_path)
            return f"Image uploaded successfully to post {post_id}"
    
    def add_comment_to_group(self, group_name, comment):
        if group_name in self.get_groups():
            if isinstance(comment, str):
                group_comment_id = f"group_{group_name}"
                if group_comment_id not in self.__comments:
                    self.__comments[group_comment_id] = []
                self.__comments[group_comment_id].append(comment)
                return f"Comment added to group {group_name}"
        else:
            image_path = input("Enter the path of your image: ")
            if not os.path.isfile(image_path):
                return "Invalid image path"
            save_dir = "upload_images"
            if not os.path.exists(save_dir):
                os.makedirs(save_dir)
            image_name = os.path.basename(image_path)
            save_path = os.path.join(save_dir, image_name)
            shutil.copy(image_path, save_path)
            group_comment_id = f"group_{group_name}"
            if group_comment_id not in self.__comments:
                self.__comments[group_comment_id] = []
            self.__comments[group_comment_id].append(save_path)
            return f"Image uploaded successfully to group {group_name}"
        
    def delete_comment(self, post_id, comment_index):
        if post_id in self.__comments and 0 <= comment_index < len(self.__comments[post_id]):
            deleted_comment = self.__comments[post_id].pop(comment_index)
            return f"Comment '{deleted_comment}' deleted from post {post_id}"
        else:
            return f"Comment not found in post {post_id}"

class Messages(User):
    def __init__(self, username, password, email):
        super().__init__(username, password, email)
        self.__messages = {}
    
    def send_message(self, friend_name, message):
        if friend_name in self.get_friends():
            if isinstance(message, str):
                if friend_name not in self.__messages:
                    self.__messages[friend_name] = []
                self.__messages[friend_name].append(message)
                return f"Message sent to {friend_name}"
        else:
            image_path = input("Enter the path of your image: ")
            if not os.path.isfile(image_path):
                return "Invalid image path"
            save_dir = "upload_images"
            if not os.path.exists(save_dir):
                os.makedirs(save_dir)
            image_name = os.path.basename(image_path)
            save_path = os.path.join(save_dir, image_name)
            shutil.copy(image_path, save_path)
            if friend_name not in self.__messages:
                self.__messages[friend_name] = []
            self.__messages[friend_name].append(save_path)
            return f"Image uploaded successfully to {friend_name}"
            
    def delete_message(self, friend_name, message_index):
        if friend_name in self.__messages and 0 <= message_index < len(self.__messages[friend_name]):
            deleted_message = self.__messages[friend_name].pop(message_index)
            return f"Message '{deleted_message}' deleted from {friend_name}'s conversation"
        else:
            return f"Message not found in {friend_name}'s conversation"
        
    def send_group_message(self, group_name, message):
        if group_name in self.get_groups():
            if isinstance(message, str):
                group_message_id = f"group_{group_name}"
                if group_message_id not in self.__messages:
                    self.__messages[group_message_id] = []
                self.__messages[group_message_id].append(message)
                return f"Message sent to group {group_name}"
        else:
            image_path = input("Enter the path of your image: ")
            if not os.path.isfile(image_path):
                return "Invalid image path"
            save_dir = "upload_images"
            if not os.path.exists(save_dir):
                os.makedirs(save_dir)
            image_name = os.path.basename(image_path)
            save_path = os.path.join(save_dir, image_name)
            shutil.copy(image_path, save_path)
            group_message_id = f"group_{group_name}"
            if group_message_id not in self.__messages:
                self.__messages[group_message_id] = []
            self.__messages[group_message_id].append(save_path)
            return f"Image uploaded successfully to group {group_name}"
        
    def delete_group_message(self, group_name, message_index):
        group_message_id = f"group_{group_name}"
        if group_message_id in self.__messages and 0 <= message_index < len(self.__messages[group_message_id]):
            deleted_message = self.__messages[group_message_id].pop(message_index)
            return f"Message '{deleted_message}' deleted from group {group_name}"
        else:
            return f"Message not found in group {group_name}"

class Notifications(User):
    def __init__(self, username, password, email):
        super().__init__(username, password, email)
    
    def add_notification(self, notification):
        self.get_notifications().append(notification)
        return f"Notification added: {notification}"
    
    def delete_notification(self, notification_index):
        if 0 <= notification_index < len(self.get_notifications()):
            deleted_notification = self.get_notifications().pop(notification_index)
            return f"Notification '{deleted_notification}' deleted"
        else:
            return "Notification not found"

class DevicePermissions:
    def __init__(self):
        self.saved_images_dir = "saved_images"

    def request_notification_permission(self):
        # Simulate requesting notification permission
        return "Notification permission granted"

    def show_notification(self, title, message):
        # Display a notification using plyer
        notification.notify(
            title=title,
            message=message,
            app_name="Your App Name",
            timeout=10  # Notification duration in seconds
        )
        return f"Notification displayed: {title} - {message}"

    def request_storage_permission(self):
        # Simulate requesting storage permission
        return "Storage permission granted"

    def save_image_to_memory(self, image_path):
        if not os.path.isfile(image_path):
            return "Invalid image path"

        # Ensure the directory for saved images exists
        if not os.path.exists(self.saved_images_dir):
            os.makedirs(self.saved_images_dir)

        # Copy the image to the saved images directory
        image_name = os.path.basename(image_path)
        save_path = os.path.join(self.saved_images_dir, image_name)
        shutil.copy(image_path, save_path)
        return f"Image saved to {save_path}"

class Admin(User):
    def __init__(self, username, password, email):
        super().__init__(username, password, email)
    
    def delete_post_from_group(self, group_name, post_content):
        return super().delete_post_from_group(group_name, post_content)
    
    def remove_user_from_group(self, username, group_name):
        if group_name in self.get_groups():
            # In a real implementation, you would access the group's member list
            return f"User {username} removed from group {group_name}"
        else:
            return f"Group {group_name} not found"
    
    def delete_comment_from_group(self, group_name, comment_index):
        group_comment_id = f"group_{group_name}"
        if group_comment_id in self._Comments__comments and 0 <= comment_index < len(self._Comments__comments[group_comment_id]):
            deleted_comment = self._Comments__comments[group_comment_id].pop(comment_index)
            return f"Comment '{deleted_comment}' deleted from group {group_name}"
        else:
            return f"Comment not found in group {group_name}"
    
    def report_user(self, username):
        if username not in self.get_reported_users():
            self.get_reported_users().append(username)
            return f"User {username} reported successfully"
        else:
            return f"User {username} already reported"
    
    def report_post(self, post_id):
        if post_id not in self.get_reported_posts():
            self.get_reported_posts().append(post_id)
            return f"Post {post_id} reported successfully"
        else:
            return f"Post {post_id} already reported"
    
    def report_group(self, group_name):
        if group_name not in self.get_reported_groups():
            self.get_reported_groups().append(group_name)
            return f"Group {group_name} reported successfully"
        else:
            return f"Group {group_name} already reported"
    
    def block_user(self, username):
        if username not in self.get_blocked_users():
            self.get_blocked_users().append(username)
            return f"User {username} blocked successfully"
        else:
            return f"User {username} is already blocked"
    
    def unblock_user(self, username):
        if username in self.get_blocked_users():
            self.get_blocked_users().remove(username)
            return f"User {username} unblocked successfully"
        else:
            return f"User {username} is not blocked"
    
    def accept_group_request(self, group_name):
        if group_name in self.get_group_requests():
            self.get_groups().append(group_name)
            self.get_group_requests().remove(group_name)
            return f"Group request {group_name} accepted"
        else:
            return f"Group request {group_name} not found"
            
    def reject_group_request(self, group_name):
        if group_name in self.get_group_requests():  
            self.get_group_requests().remove(group_name)
            return f"Group request {group_name} rejected"
        else:
            return f"Group request {group_name} not found"
    
    def report_message(self, message_id):
        if message_id not in self.get_reported_messages():
            self.get_reported_messages().append(message_id)
            return f"Message {message_id} reported successfully"
        else:
            return f"Message {message_id} already reported"




        
# Example usage
if __name__ == "__main__":
    # Create an instance of the User class
    user = User("john_doe", "password123","joo")
    user.set_data()
    print(user.login("password123", "john_doe"))  # Login successful, welcome john_doe
    print(user.logout())  # john_doe logged out successfully
    print(user.add_friend("jane_doe"))  # You sent a friend request to jane_doe
    print(user.accept_friend("jane_doe"))  # You accepted jane_doe's friend request
    print(user.remove_friend("jane_doe"))  # jane_doe removed from your friends list
    print(user.create_post("Hello, world!"))  # You created a post: Hello, world!
    print(user.delete_post("Hello, world!"))  # You deleted the post: Hello, world!
    print(user.create_post("path/to/image.jpg"))  # Image uploaded successfully to path/to/image.jpg
    print(user.add_post_to_group("Friends", "Hello, group!"))  # Post added to group Friends
    print(user.delete_post_from_group("Friends", "Hello, group!"))  # Post Hello, group! deleted from group Friends
                