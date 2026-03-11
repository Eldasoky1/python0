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
        self.friends = []
        self.posts = []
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
        self.image_posts = []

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

    def get_groups(self):
        return self.__groups

    def friend_requests(self):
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
        self.friends = []
        self.__friend_requests=[]

    def receive_friend_request(self, from_user):
       self.__friend_requests.append(from_user)
       print(f"Friend request from {from_user.username}")


    def friend_request(self, user):
        if user == self:
            print("erm... you can't add yourself XD")
            return False

        if user in self.friends:
            print(f"You're already friends with {user.username}!")
            return False

        response = input(f"Accept friend request from {self.username}? (Y/N): ").lower()

        if response == 'y':

            self.friends.append(user)
            user.friends.append(self)
            self.__friend_requests.remove(user)
            user.__friend_requests.remove(self)
            print("Friend added!")
            return True

        elif response == 'n':
            self.__friend_requests.remove(user)
            print("Request declined")
            return False
        else:
            print("Invalid input - please type 'y' or 'n'")
            return False

    def remove_friends(self, friend_name):
        if friend_name in self.friends:
            self.friends.remove(friend_name)
            return f"{friend_name} removed from your friends list"
        else:
            return f"{friend_name} is not your friend"

    def accept_friends(self, friend_name):
        if friend_name in self.friends:
            return f"{friend_name} is already your friend"
        else:
            self.friends.append(friend_name)
            self.__friend_requests.remove(friend_name)
            return f"Friend request accepted!"

    def reject_friends(self, friend_name):
        if friend_name in self.friends:
            return f"{friend_name} is already your friend"
        else:
            self.friends.remove(friend_name)
            return f"you rejected {friend_name}'s friend request"


    def add_friends(self, friend_name):
        if friend_name not in self.users:
            print(f"{friend_name} is not a current user.")
        if friend_name not in self.friends and friend_name in self.users and friend_name in self.__friend_requests:
            if self.friend_request(friend_name) == True:
                self.accept_friends()

            else:
                self.__friend_requests.remove(friend_name)
                self.reject_friends(friend_name)

        else:
                return f"{friend_name} is already your friend"


    #Still a lot of work to be done here but I dont want to have tunnel vision. Add anything you see fit as long as it fits and makes sense and isn't unnecessary.#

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
        self.comments = {}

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
        if friend_name in self.friends():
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



class CompositionForNotifications:
    def __init__(self, username, password, email):
        self.user = User(username, password, email)
        self.messages = Messages(username, password, email)
        self.groups = Groups(username, password, email)
        self.friends = Friends(username, password, email)
        self.comments = Comments(username, password, email)
        self.__friend_requests = []
        self.__messages = []
        self.__group_requests = []

    def get_messages(self):
        return self.__messages

    def get_friend_requests(self):
        return self.__friend_requests

    def get_group_requests(self):
        return self.__group_requests

class Notifications(CompositionForNotifications):
    def __init__(self, username, password, email):
        super().__init__(username, password, email)
        self.__notifications=[]
        self.comments = []

    def get_notifications(self):
        return self.__notifications

    def notificationCollection(self):
        self.__notifications = []

        for request in self.user.__friend_requests:
            self.__notifications.append(f"Friend request from {request}")

        for group_name, updates in self.user.group_updates.items():
            if updates:
                self.__notifications.append(f"{len(updates)} updates in group {group_name}")

        for post_id, comments in self.user.comments.items():
            if comments:
                self.__notifications.append(f"{len(comments)} new comments on your post")


    def revealNotifications(self):
        self.__notifications.extend(self.comments)
        self.__notifications.extend(self.get_messages())
        self.__notifications.extend(self.get_friend_requests())
        self.__notifications.extend(self.get_group_requests())

        self.notificationCollection()

        count=1
        for notification in self.__notifications:
            print(f"{count}.{notification}")
            count+=1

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

class Admin:
    def __init__(self, username, password, email):
        self.user = User(username, password, email)
        self.messages = Messages(username, password, email)
        self.groups = Groups(username, password, email)
        self.friends = Friends(username, password, email)
        self.comments = Comments(username, password, email)

    def create_group(self, name):
        return self.groups.create_group(name)

    def delete_post_from_group(self, group_name, post_content):
        return self.groups.delete_post_from_group(group_name, post_content)

    def remove_user_from_group(self, username, group_name):
        if group_name in self.groups.get_groups():
            return f"User {username} removed from group {group_name}"
        else:
            return f"Group {group_name} not found"

    def delete_comment_from_group(self, group_name, comment_index):
        group_comment_id = f"group_{group_name}"
        try:

            comments = self.comments.comments()
            if group_comment_id in comments and 0 <= comment_index < len(comments[group_comment_id]):
                deleted_comment = comments[group_comment_id].pop(comment_index)
                return f"Comment '{deleted_comment}' deleted from group {group_name}"
            else:
                return f"Comment not found in group {group_name}"
        except AttributeError:
            return "Comments system not available"

    def report_user(self, username):
        return self.user.report_user(username)

    def block_user(self, username):
        return self.user.block_user(username)

    def unblock_user(self, username):
        return self.user.unblock_user(username)

    def accept_group_request(self, group_name):
        if group_name in self.user.get_group_requests():
            self.user.get_groups().append(group_name)
            self.user.get_group_requests().remove(group_name)
            return f"Group request {group_name} accepted"
        else:
            return f"Group request {group_name} not found"

    def reject_group_request(self, group_name):
        if group_name in self.user.get_group_requests():
            self.user.get_group_requests().remove(group_name)
            return f"Group request {group_name} rejected"
        else:
            return f"Group request {group_name} not found"

    def report_message(self, message_id):
        return self.messages.report_message(message_id)
    
    
    