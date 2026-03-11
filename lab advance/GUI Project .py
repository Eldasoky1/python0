import customtkinter as ctk
from PIL import Image, ImageTk
from tkinter import messagebox, filedialog
import threading
import mysql.connector
from mysql.connector import Error
from datetime import datetime
import bcrypt
from uuid import uuid4
import os
import socket
import pickle
import io

# Initialize CustomTkinter
ctk.set_appearance_mode("Dark")  # Dark theme
ctk.set_default_color_theme("blue")  # Use a custom theme if needed

# Database Connection Class
class DatabaseConnection:
    _instance = None
    connection = None

    def __new__(cls):
        if not cls._instance:
            cls._instance = super().__new__(cls)
            try:
                cls.connection = mysql.connector.connect(
                    host="localhost",
                    user="root",
                    password="FbClone@1234",
                    database="facebook_clone"
                )
                print("Database connection established")
                cls.cursor = cls.connection.cursor(buffered=True)
            except Error as e:
                print(f"Connection failed: {e}")
                raise
        return cls._instance


# Login Page (Riot Games Style)
class LoginPage(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.title("Login - Riot Style")
        self.geometry("400x500")
        self.resizable(False, False)

        self.db = DatabaseConnection().connection
        self.cursor = DatabaseConnection().cursor

        # Logo
        logo_image = ctk.CTkImage(light_image=Image.open("riot_logo.png"), size=(150, 150))
        self.logo_label = ctk.CTkLabel(self, image=logo_image, text="")
        self.logo_label.pack(pady=20)

        # Email Field
        self.email_var = ctk.StringVar()
        self.email_entry = ctk.CTkEntry(
            self,
            placeholder_text="Enter your email",
            textvariable=self.email_var,
            width=300,
            height=40,
            border_width=2,
            corner_radius=10,
            fg_color="#1e1e1e",
            text_color="white"
        )
        self.email_entry.insert(0, "@")  # Pre-fill with @ symbol
        self.email_entry.pack(pady=10)

        # Password Field
        self.password_var = ctk.StringVar()
        self.password_entry = ctk.CTkEntry(
            self,
            placeholder_text="Enter your password",
            textvariable=self.password_var,
            show="*",
            width=300,
            height=40,
            border_width=2,
            corner_radius=10,
            fg_color="#1e1e1e",
            text_color="white"
        )
        self.password_entry.pack(pady=10)

        # Show/Hide Password Button
        self.show_password = ctk.BooleanVar(value=False)
        self.toggle_button = ctk.CTkCheckBox(
            self,
            text="👁️",
            variable=self.show_password,
            command=self.toggle_password_visibility,
            width=30,
            height=30,
            fg_color="#6e00ff",
            hover_color="#8a00ff"
        )
        self.toggle_button.place(x=320, y=210)

        # Login Button
        self.login_button = ctk.CTkButton(
            self,
            text="Login",
            command=self.login,
            width=300,
            height=40,
            corner_radius=10,
            fg_color="#6e00ff",
            hover_color="#8a00ff",
            text_color="white"
        )
        self.login_button.pack(pady=20)

        # Create Account Button
        self.create_account_button = ctk.CTkButton(
            self,
            text="Create Account",
            command=self.create_account,
            width=300,
            height=40,
            corner_radius=10,
            fg_color="#444444",
            hover_color="#666666",
            text_color="white"
        )
        self.create_account_button.pack()

    def toggle_password_visibility(self):
        if self.show_password.get():
            self.password_entry.configure(show="")
        else:
            self.password_entry.configure(show="*")

    def login(self):
        email = self.email_var.get()
        password = self.password_var.get().encode()

        if "@" not in email:
            messagebox.showerror("Error", "Invalid email format.")
            return

        try:
            self.cursor.execute("SELECT user_id, name, password_hash FROM users WHERE email = %s", (email,))
            result = self.cursor.fetchone()
            if result:
                stored_user_id, stored_name, stored_hash = result
                if bcrypt.checkpw(password, stored_hash.encode()):
                    messagebox.showinfo("Success", f"Welcome back, {stored_name}!")
                    self.destroy()
                    app = MainApp(user_id=stored_user_id)
                    app.mainloop()
                else:
                    messagebox.showerror("Error", "Invalid email or password.")
            else:
                messagebox.showerror("Error", "Invalid email or password.")
        except Error as e:
            messagebox.showerror("Error", f"Database error: {e}")

    def create_account(self):
        registration_window = RegistrationPage(self)
        registration_window.grab_set()


# Registration Page
class RegistrationPage(ctk.CTkToplevel):
    def __init__(self, parent):
        super().__init__(parent)
        self.title("Create Account")
        self.geometry("400x650")
        self.resizable(False, False)

        # Form Fields
        self.name_var = ctk.StringVar()
        self.email_var = ctk.StringVar()
        self.password_var = ctk.StringVar()
        self.bio_var = ctk.StringVar()

        # Name Field
        self.name_entry = ctk.CTkEntry(
            self,
            placeholder_text="Enter your name",
            textvariable=self.name_var,
            width=300,
            height=40,
            corner_radius=10,
            fg_color="#1e1e1e",
            text_color="white"
        )
        self.name_entry.pack(pady=10)

        # Email Field
        self.email_entry = ctk.CTkEntry(
            self,
            placeholder_text="Enter your email",
            textvariable=self.email_var,
            width=300,
            height=40,
            corner_radius=10,
            fg_color="#1e1e1e",
            text_color="white"
        )
        self.email_entry.pack(pady=10)

        # Password Field
        self.password_entry = ctk.CTkEntry(
            self,
            placeholder_text="Enter your password",
            textvariable=self.password_var,
            show="*",
            width=300,
            height=40,
            corner_radius=10,
            fg_color="#1e1e1e",
            text_color="white"
        )
        self.password_entry.pack(pady=10)

        # Bio Field
        self.bio_entry = ctk.CTkEntry(
            self,
            placeholder_text="Enter your bio",
            textvariable=self.bio_var,
            width=300,
            height=40,
            corner_radius=10,
            fg_color="#1e1e1e",
            text_color="white"
        )
        self.bio_entry.pack(pady=10)

        # Profile Picture Button
        self.profile_pic_path = ""
        self.profile_pic_button = ctk.CTkButton(
            self,
            text="Upload Profile Picture",
            command=self.upload_profile_pic,
            width=300,
            height=40,
            corner_radius=10,
            fg_color="#6e00ff",
            hover_color="#8a00ff",
            text_color="white"
        )
        self.profile_pic_button.pack(pady=10)

        # Password Strength Meter
        self.strength_meter = ctk.CTkProgressBar(self, width=300, height=10, progress_color="red")
        self.strength_meter.set(0)
        self.strength_meter.pack(pady=5)
        self.password_var.trace("w", self.update_strength_meter)

        # Submit Button
        self.submit_button = ctk.CTkButton(
            self,
            text="Register",
            command=self.register,
            width=300,
            height=40,
            corner_radius=10,
            fg_color="#6e00ff",
            hover_color="#8a00ff",
            text_color="white"
        )
        self.submit_button.pack(pady=20)

    def update_strength_meter(self, *args):
        password = self.password_var.get()
        strength = min(len(password) / 10, 1)  # More granular strength calculation
        color = "red" if strength < 0.5 else "yellow" if strength < 0.75 else "green"
        self.strength_meter.set(strength)
        self.strength_meter.configure(progress_color=color)

    def upload_profile_pic(self):
        file_path = filedialog.askopenfilename(
            title="Select Profile Picture",
            filetypes=[("Image Files", "*.png *.jpg *.jpeg")]
        )
        if file_path:
            self.profile_pic_path = file_path
            messagebox.showinfo("Success", "Profile picture selected!")

    def register(self):
        name = self.name_var.get()
        email = self.email_var.get()
        password = self.password_var.get()
        bio = self.bio_var.get()

        if "@" not in email:
            messagebox.showerror("Error", "Invalid email format.")
            return

        if len(password) < 6:
            messagebox.showerror("Error", "Password must be at least 6 characters.")
            return

        hashed_pw = bcrypt.hashpw(password.encode(), bcrypt.gensalt())

        try:
            cursor = DatabaseConnection().cursor
            
            # Handle profile picture
            profile_pic_data = None
            if self.profile_pic_path:
                with open(self.profile_pic_path, "rb") as file:
                    profile_pic_data = file.read()
            
            cursor.execute(
                """INSERT INTO users (user_id, name, email, password_hash, bio, profile_pic) 
                VALUES (%s, %s, %s, %s, %s, %s)""",
                (str(uuid4()), name, email, hashed_pw, bio, profile_pic_data)
            )
            DatabaseConnection().connection.commit()
            messagebox.showinfo("Success", "Account created successfully!")
            self.destroy()
        except Error as e:
            messagebox.showerror("Error", f"Database error: {e}")


# Main Application Window
class MainApp(ctk.CTk):
    def __init__(self, user_id):
        super().__init__()
        self.title("Social Media App")
        self.geometry("1200x700")
        self.resizable(True, True)
        self.user_id = user_id
        self.current_page = None
        self.current_friend_id = None
        
        # Socket for messaging
        self.socket = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        self.server_address = ('127.0.0.1', 9999)
        self.listening = False
        
        # Start listening for messages in background
        self.start_message_listener()

        # Navigation Bar
        self.nav_bar = ctk.CTkFrame(self, height=60, fg_color="#121212")
        self.nav_bar.pack(fill="x", padx=5, pady=5)

        # Pages dictionary to hold different frames
        self.pages = {
            "Home": self.create_home_page,
            "Messages": self.create_messages_page,
            "Friends": self.create_friends_page,
            "Notifications": self.create_notifications_page,
            "Profile": self.create_profile_page
        }

        # Navigation Buttons
        icons = {
            "🏠": "Home",
            "💬": "Messages",
            "👥": "Friends",
            "🔔": "Notifications",
            "👤": "Profile"
        }
        
        for idx, (icon, label) in enumerate(icons.items()):
            button = ctk.CTkButton(
                self.nav_bar,
                text=f"{icon} {label}",
                width=120,
                height=50,
                corner_radius=10,
                fg_color="#1e1e1e",
                hover_color="#6e00ff",
                command=lambda l=label: self.show_page(l),
                text_color="white"
            )
            button.grid(row=0, column=idx, padx=5, pady=5)

        # Main Content Frame
        self.main_frame = ctk.CTkFrame(self, fg_color="#1e1e1e")
        self.main_frame.pack(fill="both", expand=True, padx=5, pady=5)

        # Show home page by default
        self.show_page("Home")
        
    def start_message_listener(self):
        """Start a thread to listen for incoming messages"""
        if not self.listening:
            self.listening = True
            threading.Thread(target=self.listen_for_messages, daemon=True).start()
            
    def listen_for_messages(self):
        """Listen for incoming messages from the server"""
        listener = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        listener.bind(('0.0.0.0', 9998))  # Different port for receiving
        
        while self.listening:
            try:
                data, _ = listener.recvfrom(4096)
                message = pickle.loads(data)
                
                # Only process if we're the intended recipient
                if message['receiver_id'] == self.user_id:
                    # Update UI if we're on the messages page
                    if self.current_page == "Messages" and hasattr(self, 'message_box'):
                        self.after(0, self.display_message, message)
            except Exception as e:
                print(f"Error receiving message: {e}")
                
    def display_message(self, message):
        """Display a received message in the chat box"""
        try:
            cursor = DatabaseConnection().cursor
            cursor.execute("SELECT name FROM users WHERE user_id = %s", (message['sender_id'],))
            sender_name = cursor.fetchone()[0]
            
            if message['type'] == 'text':
                self.message_box.insert("end", f"{sender_name}: {message['content']}\n")
            elif message['type'] == 'image':
                self.message_box.insert("end", f"{sender_name}: [Image]\n")
        except Error as e:
            print(f"Error displaying message: {e}")

    def show_page(self, page_name):
        # Destroy current page if exists
        for widget in self.main_frame.winfo_children():
            widget.destroy()
        
        # Create and show the selected page
        self.current_page = page_name
        self.pages[page_name]()

    def create_home_page(self):
        # Home Page Content
        home_frame = ctk.CTkFrame(self.main_frame, fg_color="#1e1e1e")
        home_frame.pack(fill="both", expand=True)
        
        # Create Post Section
        self.post_content = ctk.StringVar()
        self.post_image_path = None
        
        post_frame = ctk.CTkFrame(home_frame, fg_color="#252525")
        post_frame.pack(fill="x", padx=10, pady=10)
        
        ctk.CTkLabel(post_frame, text="Create Post", font=("Arial", 16), text_color="white").pack(pady=5)
        
        self.post_entry = ctk.CTkEntry(
            post_frame,
            textvariable=self.post_content,
            placeholder_text="What's on your mind?",
            width=500,
            height=40,
            fg_color="#1e1e1e",
            text_color="white"
        )
        self.post_entry.pack(pady=5)
        
        ctk.CTkButton(
            post_frame,
            text="Add Image",
            command=self.upload_post_image,
            width=100,
            fg_color="#6e00ff",
            hover_color="#8a00ff",
            text_color="white"
        ).pack(pady=5)
        
        ctk.CTkButton(
            post_frame,
            text="Post",
            command=self.create_post,
            width=100,
            fg_color="#6e00ff",
            hover_color="#8a00ff",
            text_color="white"
        ).pack(pady=5)
        
        # Posts Feed
        self.posts_frame = ctk.CTkScrollableFrame(home_frame, fg_color="#1e1e1e")
        self.posts_frame.pack(fill="both", expand=True, padx=10, pady=10)
        
        # Load posts
        threading.Thread(target=self.load_posts).start()

    def create_messages_page(self):
        # Messages Page Content
        messages_frame = ctk.CTkFrame(self.main_frame, fg_color="#1e1e1e")
        messages_frame.pack(fill="both", expand=True)
        
        # Chat Interface
        chat_frame = ctk.CTkFrame(messages_frame, fg_color="#252525")
        chat_frame.pack(fill="both", expand=True, padx=10, pady=10)
        
        # User List
        self.user_list = ctk.CTkScrollableFrame(chat_frame, width=250, fg_color="#252525")
        self.user_list.pack(side="left", fill="y", padx=5, pady=5)
        
        # Populate User List
        threading.Thread(target=self.populate_user_list).start()
        
        # Message Box
        self.message_box = ctk.CTkTextbox(
            chat_frame, 
            width=600, 
            height=400, 
            fg_color="#121212",
            text_color="white"
        )
        self.message_box.pack(side="right", fill="both", expand=True, padx=5, pady=5)
        
        # Message Input
        self.message_input = ctk.CTkEntry(
            chat_frame, 
            placeholder_text="Type a message...", 
            width=500, 
            height=40,
            fg_color="#1e1e1e",
            text_color="white"
        )
        self.message_input.pack(side="bottom", pady=10)
        
        self.send_button = ctk.CTkButton(
            chat_frame,
            text="Send",
            command=self.send_message,
            width=100,
            height=40,
            corner_radius=10,
            fg_color="#6e00ff",
            hover_color="#8a00ff",
            text_color="white"
        )
        self.send_button.pack(side="bottom", pady=10)

    def create_friends_page(self):
        # Friends Page Content
        friends_frame = ctk.CTkFrame(self.main_frame, fg_color="#1e1e1e")
        friends_frame.pack(fill="both", expand=True)
        
        ctk.CTkLabel(
            friends_frame, 
            text="Friends List", 
            font=("Arial", 16),
            text_color="white"
        ).pack(pady=10)
        
        self.friends_list = ctk.CTkScrollableFrame(friends_frame, fg_color="#252525")
        self.friends_list.pack(fill="both", expand=True, padx=10, pady=10)
        
        # Load friends
        threading.Thread(target=self.load_friends).start()

    def create_notifications_page(self):
        # Notifications Page Content
        notifications_frame = ctk.CTkFrame(self.main_frame, fg_color="#1e1e1e")
        notifications_frame.pack(fill="both", expand=True)
        
        ctk.CTkLabel(
            notifications_frame, 
            text="Notifications", 
            font=("Arial", 16),
            text_color="white"
        ).pack(pady=10)
        
        self.notifications_list = ctk.CTkScrollableFrame(notifications_frame, fg_color="#252525")
        self.notifications_list.pack(fill="both", expand=True, padx=10, pady=10)
        
        # Load notifications
        threading.Thread(target=self.load_notifications).start()

    def create_profile_page(self):
        # Profile Page Content
        profile_frame = ctk.CTkFrame(self.main_frame, fg_color="#1e1e1e")
        profile_frame.pack(fill="both", expand=True)
        
        # Profile Header
        header_frame = ctk.CTkFrame(profile_frame, fg_color="#252525")
        header_frame.pack(fill="x", padx=10, pady=10)
        
        # Get user data
        try:
            cursor = DatabaseConnection().cursor
            cursor.execute("SELECT name, bio, profile_pic FROM users WHERE user_id = %s", (self.user_id,))
            name, bio, profile_pic = cursor.fetchone()
            
            # Profile Picture
            if profile_pic:
                image = Image.open(io.BytesIO(profile_pic))
                image = image.resize((150, 150))
                photo = ImageTk.PhotoImage(image)
                
                self.profile_image_label = ctk.CTkLabel(
                    header_frame,
                    image=photo,
                    text=""
                )
                self.profile_image_label.image = photo  # Keep a reference
                self.profile_image_label.pack(side="left", padx=20, pady=10)
            else:
                # Default profile picture
                self.profile_image_label = ctk.CTkLabel(
                    header_frame,
                    text="👤",
                    font=("Arial", 60),
                    text_color="white"
                )
                self.profile_image_label.pack(side="left", padx=20, pady=10)
            
            # Profile Info
            info_frame = ctk.CTkFrame(header_frame, fg_color="transparent")
            info_frame.pack(side="left", fill="y", padx=20, pady=10)
            
            ctk.CTkLabel(
                info_frame,
                text=name,
                font=("Arial", 20, "bold"),
                text_color="white"
            ).pack(anchor="w")
            
            ctk.CTkLabel(
                info_frame,
                text=bio if bio else "No bio yet",
                font=("Arial", 14),
                text_color="white",
                wraplength=400
            ).pack(anchor="w", pady=5)
            
            # Edit Profile Button
            ctk.CTkButton(
                info_frame,
                text="Edit Profile",
                command=self.edit_profile,
                width=100,
                fg_color="#6e00ff",
                hover_color="#8a00ff",
                text_color="white"
            ).pack(anchor="w", pady=10)
            
        except Error as e:
            print(f"Error loading profile: {e}")
        
        # User's Posts
        posts_frame = ctk.CTkFrame(profile_frame, fg_color="#252525")
        posts_frame.pack(fill="both", expand=True, padx=10, pady=10)
        
        ctk.CTkLabel(
            posts_frame,
            text="Your Posts",
            font=("Arial", 16),
            text_color="white"
        ).pack(pady=10)
        
        self.user_posts_frame = ctk.CTkScrollableFrame(posts_frame, fg_color="#1e1e1e")
        self.user_posts_frame.pack(fill="both", expand=True, padx=10, pady=10)
        
        # Load user's posts
        threading.Thread(target=self.load_user_posts).start()

    def populate_user_list(self):
        try:
            cursor = DatabaseConnection().cursor
            cursor.execute("SELECT user_id, name, profile_pic FROM users WHERE user_id != %s", (self.user_id,))
            users = cursor.fetchall()
            
            for widget in self.user_list.winfo_children():
                widget.destroy()
            
            for user_id, name, profile_pic in users:
                user_frame = ctk.CTkFrame(self.user_list, fg_color="#252525", height=60)
                user_frame.pack(fill="x", pady=5)
                
                # Profile picture or default icon
                if profile_pic:
                    image = Image.open(io.BytesIO(profile_pic))
                    image = image.resize((40, 40))
                    photo = ImageTk.PhotoImage(image)
                    
                    pic_label = ctk.CTkLabel(
                        user_frame,
                        image=photo,
                        text=""
                    )
                    pic_label.image = photo  # Keep reference
                    pic_label.pack(side="left", padx=5)
                else:
                    pic_label = ctk.CTkLabel(
                        user_frame,
                        text="👤",
                        font=("Arial", 20),
                        text_color="white"
                    )
                    pic_label.pack(side="left", padx=5)
                
                # User name
                ctk.CTkLabel(
                    user_frame,
                    text=name,
                    text_color="white"
                ).pack(side="left", padx=10)
                
                # Chat button
                ctk.CTkButton(
                    user_frame,
                    text="Chat",
                    command=lambda u=user_id: self.start_chat(u),
                    width=60,
                    fg_color="#6e00ff",
                    hover_color="#8a00ff",
                    text_color="white"
                ).pack(side="right", padx=5)
                
        except Error as e:
            print(f"Error fetching users: {e}")

    def start_chat(self, friend_id):
        self.current_friend_id = friend_id
        self.message_box.delete("1.0", "end")
        
        try:
            cursor = DatabaseConnection().cursor
            cursor.execute(
                """SELECT m.content, u.name, m.timestamp 
                FROM messages m
                JOIN users u ON m.sender_id = u.user_id
                WHERE (sender_id = %s AND receiver_id = %s) OR (sender_id = %s AND receiver_id = %s)
                ORDER BY m.timestamp""",
                (self.user_id, friend_id, friend_id, self.user_id)
            )
            messages = cursor.fetchall()
            
            for content, sender_name, timestamp in messages:
                prefix = "You" if sender_name == self.user_id else sender_name
                self.message_box.insert("end", f"{prefix}: {content}\n")
                
        except Error as e:
            print(f"Error loading messages: {e}")

    def send_message(self):
        content = self.message_input.get()
        if not content or not self.current_friend_id:
            return

        try:
            # Create message package
            message_package = {
                'type': 'text',
                'message_id': str(uuid4()),
                'sender_id': self.user_id,
                'receiver_id': self.current_friend_id,
                'content': content,
                'status': 'sent',
                'timestamp': datetime.now().isoformat()
            }
            
            # Send via UDP
            self.socket.sendto(pickle.dumps(message_package), self.server_address)
            
            # Also store in database
            cursor = DatabaseConnection().cursor
            cursor.execute(
                "INSERT INTO messages (message_id, sender_id, receiver_id, content, status, timestamp) VALUES (%s, %s, %s, %s, %s, NOW())",
                (message_package['message_id'], self.user_id, self.current_friend_id, content, "sent")
            )
            DatabaseConnection().connection.commit()
            
            self.message_box.insert("end", f"You: {content}\n")
            self.message_input.delete(0, "end")
        except Error as e:
            print(f"Error sending message: {e}")

    def upload_post_image(self):
        file_path = filedialog.askopenfilename(
            title="Select Image for Post",
            filetypes=[("Image Files", "*.png *.jpg *.jpeg")]
        )
        if file_path:
            self.post_image_path = file_path
            messagebox.showinfo("Success", "Image selected for post!")

    def create_post(self):
        content = self.post_content.get()
        if not content and not self.post_image_path:
            messagebox.showerror("Error", "Post cannot be empty!")
            return

        try:
            cursor = DatabaseConnection().cursor
            
            # Handle post image
            image_data = None
            if self.post_image_path:
                with open(self.post_image_path, "rb") as file:
                    image_data = file.read()
            
            cursor.execute(
                """INSERT INTO posts (post_id, user_id, content, image, timestamp) 
                VALUES (%s, %s, %s, %s, NOW())""",
                (str(uuid4()), self.user_id, content, image_data)
            )
            DatabaseConnection().connection.commit()
            
            messagebox.showinfo("Success", "Post created successfully!")
            self.post_content.set("")
            self.post_image_path = None
            
            # Refresh posts
            if self.current_page == "Home":
                self.load_posts()
            elif self.current_page == "Profile":
                self.load_user_posts()
                
        except Error as e:
            messagebox.showerror("Error", f"Failed to create post: {e}")

    def load_posts(self):
        try:
            cursor = DatabaseConnection().cursor
            cursor.execute(
                """SELECT p.post_id, p.content, p.image, p.timestamp, u.name, u.profile_pic 
                FROM posts p
                JOIN users u ON p.user_id = u.user_id
                ORDER BY p.timestamp DESC"""
            )
            posts = cursor.fetchall()
            
            for widget in self.posts_frame.winfo_children():
                widget.destroy()
            
            for post_id, content, image, timestamp, author_name, author_pic in posts:
                post_frame = ctk.CTkFrame(self.posts_frame, fg_color="#252525", corner_radius=10)
                post_frame.pack(fill="x", padx=5, pady=10)
                
                # Post header with author info
                header_frame = ctk.CTkFrame(post_frame, fg_color="transparent")
                header_frame.pack(fill="x", padx=10, pady=5)
                
                # Author profile picture
                if author_pic:
                    author_image = Image.open(io.BytesIO(author_pic))
                    author_image = author_image.resize((40, 40))
                    author_photo = ImageTk.PhotoImage(author_image)
                    
                    author_pic_label = ctk.CTkLabel(
                        header_frame,
                        image=author_photo,
                        text=""
                    )
                    author_pic_label.image = author_photo
                    author_pic_label.pack(side="left", padx=5)
                else:
                    author_pic_label = ctk.CTkLabel(
                        header_frame,
                        text="👤",
                        font=("Arial", 20),
                        text_color="white"
                    )
                    author_pic_label.pack(side="left", padx=5)
                
                # Author name and timestamp
                info_frame = ctk.CTkFrame(header_frame, fg_color="transparent")
                info_frame.pack(side="left", fill="x", expand=True, padx=5)
                
                ctk.CTkLabel(
                    info_frame,
                    text=author_name,
                    font=("Arial", 14, "bold"),
                    text_color="white"
                ).pack(anchor="w")
                
                ctk.CTkLabel(
                    info_frame,
                    text=timestamp.strftime("%Y-%m-%d %H:%M"),
                    font=("Arial", 10),
                    text_color="gray"
                ).pack(anchor="w")
                
                # Post content
                if content:
                    ctk.CTkLabel(
                        post_frame,
                        text=content,
                        font=("Arial", 12),
                        text_color="white",
                        wraplength=600,
                        justify="left"
                    ).pack(fill="x", padx=10, pady=5)
                
                # Post image if exists
                if image:
                    try:
                        post_image = Image.open(io.BytesIO(image))
                        post_image = post_image.resize((400, 400))  # Resize for display
                        post_photo = ImageTk.PhotoImage(post_image)
                        
                        image_label = ctk.CTkLabel(
                            post_frame,
                            image=post_photo,
                            text=""
                        )
                        image_label.image = post_photo
                        image_label.pack(pady=10)
                    except Exception as e:
                        print(f"Error displaying post image: {e}")
                
                # Like and comment buttons
                actions_frame = ctk.CTkFrame(post_frame, fg_color="transparent")
                actions_frame.pack(fill="x", padx=10, pady=5)
                
                ctk.CTkButton(
                    actions_frame,
                    text="👍 Like",
                    width=80,
                    fg_color="#252525",
                    hover_color="#6e00ff",
                    text_color="white"
                ).pack(side="left", padx=5)
                
                ctk.CTkButton(
                    actions_frame,
                    text="💬 Comment",
                    width=80,
                    fg_color="#252525",
                    hover_color="#6e00ff",
                    text_color="white"
                ).pack(side="left", padx=5)
                
        except Error as e:
            print(f"Error loading posts: {e}")

    def load_user_posts(self):
        try:
            cursor = DatabaseConnection().cursor
            cursor.execute(
                """SELECT p.post_id, p.content, p.image, p.timestamp 
                FROM posts p
                WHERE p.user_id = %s
                ORDER BY p.timestamp DESC""",
                (self.user_id,)
            )
            posts = cursor.fetchall()
            
            for widget in self.user_posts_frame.winfo_children():
                widget.destroy()
            
            for post_id, content, image, timestamp in posts:
                post_frame = ctk.CTkFrame(self.user_posts_frame, fg_color="#252525", corner_radius=10)
                post_frame.pack(fill="x", padx=5, pady=10)
                
                # Post header with timestamp
                ctk.CTkLabel(
                    post_frame,
                    text=timestamp.strftime("%Y-%m-%d %H:%M"),
                    font=("Arial", 10),
                    text_color="gray"
                ).pack(anchor="w", padx=10, pady=5)
                
                # Post content
                if content:
                    ctk.CTkLabel(
                        post_frame,
                        text=content,
                        font=("Arial", 12),
                        text_color="white",
                        wraplength=600,
                        justify="left"
                    ).pack(fill="x", padx=10, pady=5)
                
                # Post image if exists
                if image:
                    try:
                        post_image = Image.open(io.BytesIO(image))
                        post_image = post_image.resize((400, 400))  # Resize for display
                        post_photo = ImageTk.PhotoImage(post_image)
                        
                        image_label = ctk.CTkLabel(
                            post_frame,
                            image=post_photo,
                            text=""
                        )
                        image_label.image = post_photo
                        image_label.pack(pady=10)
                    except Exception as e:
                        print(f"Error displaying post image: {e}")
                
                # Delete button for user's own posts
                ctk.CTkButton(
                    post_frame,
                    text="Delete",
                    command=lambda pid=post_id: self.delete_post(pid),
                    width=80,
                    fg_color="#ff0000",
                    hover_color="#ff5555",
                    text_color="white"
                ).pack(pady=5)
                
        except Error as e:
            print(f"Error loading user posts: {e}")

    def load_friends(self):
        try:
            cursor = DatabaseConnection().cursor
            cursor.execute(
                """SELECT u.user_id, u.name, u.profile_pic 
                FROM users u
                JOIN friends f ON u.user_id = f.friend_id
                WHERE f.user_id = %s""",
                (self.user_id,)
            )
            friends = cursor.fetchall()
            
            for widget in self.friends_list.winfo_children():
                widget.destroy()
            
            for friend_id, name, profile_pic in friends:
                friend_frame = ctk.CTkFrame(self.friends_list, fg_color="#252525", height=60)
                friend_frame.pack(fill="x", pady=5)
                
                # Friend profile picture
                if profile_pic:
                                        image = Image.open(io.BytesIO(profile_pic))
                    image = image.resize((40, 40))
                    photo = ImageTk.PhotoImage(image)
                    
                    pic_label = ctk.CTkLabel(
                        friend_frame,
                        image=photo,
                        text=""
                    )
                    pic_label.image = photo
                    pic_label.pack(side="left", padx=5)
                else:
                    pic_label = ctk.CTkLabel(
                        friend_frame,
                        text="👤",
                        font=("Arial", 20),
                        text_color="white"
                    )
                    pic_label.pack(side="left", padx=5)
                
                # Friend name
                ctk.CTkLabel(
                    friend_frame,
                    text=name,
                    text_color="white"
                ).pack(side="left", padx=10, expand=True, fill="x")
                
                # Message button
                ctk.CTkButton(
                    friend_frame,
                    text="Message",
                    command=lambda fid=friend_id: self.start_chat(fid),
                    width=80,
                    fg_color="#6e00ff",
                    hover_color="#8a00ff",
                    text_color="white"
                ).pack(side="right", padx=5)
                
                # Remove friend button
                ctk.CTkButton(
                    friend_frame,
                    text="Remove",
                    command=lambda fid=friend_id, n=name: self.remove_friend(fid, n),
                    width=80,
                    fg_color="#ff0000",
                    hover_color="#ff5555",
                    text_color="white"
                ).pack(side="right", padx=5)
                
        except Error as e:
            print(f"Error loading friends: {e}")

    def remove_friend(self, friend_id, friend_name):
        try:
            confirm = messagebox.askyesno("Confirm", f"Remove {friend_name} from friends?")
            if not confirm:
                return
            
            cursor = DatabaseConnection().cursor
            # Remove both directions of friendship
            cursor.execute("DELETE FROM friends WHERE user_id = %s AND friend_id = %s", (self.user_id, friend_id))
            cursor.execute("DELETE FROM friends WHERE user_id = %s AND friend_id = %s", (friend_id, self.user_id))
            DatabaseConnection().connection.commit()
            
            # Refresh friends list
            if self.current_page == "Friends":
                self.load_friends()
                
            messagebox.showinfo("Success", f"{friend_name} has been removed from your friends list")
        except Error as e:
            messagebox.showerror("Error", f"Failed to remove friend: {e}")

    def load_notifications(self):
        try:
            cursor = DatabaseConnection().cursor
            cursor.execute(
                """SELECT n.notification_id, n.type, n.message, n.status, n.created_at, u.name 
                FROM notifications n
                JOIN users u ON n.sender_id = u.user_id
                WHERE n.user_id = %s
                ORDER BY n.created_at DESC""",
                (self.user_id,)
            )
            notifications = cursor.fetchall()
            
            for widget in self.notifications_list.winfo_children():
                widget.destroy()
            
            for notif_id, notif_type, message, status, timestamp, sender_name in notifications:
                notif_frame = ctk.CTkFrame(self.notifications_list, fg_color="#252525", height=60)
                notif_frame.pack(fill="x", pady=5)
                
                # Notification icon based on type
                icon = "🔔"
                if notif_type == "friend_request":
                    icon = "👥"
                elif notif_type == "message":
                    icon = "💬"
                elif notif_type == "like":
                    icon = "👍"
                
                ctk.CTkLabel(
                    notif_frame,
                    text=icon,
                    font=("Arial", 16),
                    text_color="white"
                ).pack(side="left", padx=5)
                
                # Notification content
                content_frame = ctk.CTkFrame(notif_frame, fg_color="transparent")
                content_frame.pack(side="left", fill="x", expand=True, padx=5)
                
                ctk.CTkLabel(
                    content_frame,
                    text=f"{sender_name}: {message}",
                    text_color="white",
                    wraplength=400,
                    justify="left"
                ).pack(anchor="w")
                
                ctk.CTkLabel(
                    content_frame,
                    text=timestamp.strftime("%Y-%m-%d %H:%M"),
                    font=("Arial", 10),
                    text_color="gray"
                ).pack(anchor="w")
                
                # Mark as read button
                if status == "unread":
                    ctk.CTkButton(
                        notif_frame,
                        text="Mark Read",
                        command=lambda nid=notif_id: self.mark_notification_read(nid),
                        width=80,
                        fg_color="#6e00ff",
                        hover_color="#8a00ff",
                        text_color="white"
                    ).pack(side="right", padx=5)
                
        except Error as e:
            print(f"Error loading notifications: {e}")

    def mark_notification_read(self, notification_id):
        try:
            cursor = DatabaseConnection().cursor
            cursor.execute(
                "UPDATE notifications SET status = 'read' WHERE notification_id = %s",
                (notification_id,)
            )
            DatabaseConnection().connection.commit()
            
            # Refresh notifications
            if self.current_page == "Notifications":
                self.load_notifications()
        except Error as e:
            messagebox.showerror("Error", f"Failed to mark notification as read: {e}")

    def delete_post(self, post_id):
        try:
            confirm = messagebox.askyesno("Confirm", "Delete this post?")
            if not confirm:
                return
            
            cursor = DatabaseConnection().cursor
            cursor.execute("DELETE FROM posts WHERE post_id = %s AND user_id = %s", (post_id, self.user_id))
            DatabaseConnection().connection.commit()
            
            # Refresh posts
            if self.current_page == "Home":
                self.load_posts()
            elif self.current_page == "Profile":
                self.load_user_posts()
                
            messagebox.showinfo("Success", "Post deleted successfully")
        except Error as e:
            messagebox.showerror("Error", f"Failed to delete post: {e}")

    def edit_profile(self):
        edit_window = ctk.CTkToplevel(self)
        edit_window.title("Edit Profile")
        edit_window.geometry("400x500")
        edit_window.resizable(False, False)
        
        # Get current profile data
        try:
            cursor = DatabaseConnection().cursor
            cursor.execute(
                "SELECT name, email, bio, profile_pic FROM users WHERE user_id = %s",
                (self.user_id,)
            )
            name, email, bio, profile_pic = cursor.fetchone()
            
            # Variables for form fields
            self.edit_name_var = ctk.StringVar(value=name)
            self.edit_email_var = ctk.StringVar(value=email)
            self.edit_bio_var = ctk.StringVar(value=bio if bio else "")
            self.edit_profile_pic_path = None
            
            # Profile Picture
            profile_pic_frame = ctk.CTkFrame(edit_window, fg_color="transparent")
            profile_pic_frame.pack(pady=10)
            
            if profile_pic:
                image = Image.open(io.BytesIO(profile_pic))
                image = image.resize((100, 100))
                self.edit_profile_photo = ImageTk.PhotoImage(image)
                
                self.edit_profile_pic_label = ctk.CTkLabel(
                    profile_pic_frame,
                    image=self.edit_profile_photo,
                    text=""
                )
            else:
                self.edit_profile_pic_label = ctk.CTkLabel(
                    profile_pic_frame,
                    text="👤",
                    font=("Arial", 40),
                    text_color="white"
                )
            self.edit_profile_pic_label.pack()
            
            ctk.CTkButton(
                profile_pic_frame,
                text="Change Picture",
                command=lambda: self.change_profile_pic(edit_window),
                width=150,
                fg_color="#6e00ff",
                hover_color="#8a00ff",
                text_color="white"
            ).pack(pady=5)
            
            # Name Field
            ctk.CTkLabel(
                edit_window,
                text="Name:",
                text_color="white"
            ).pack(anchor="w", padx=20)
            
            ctk.CTkEntry(
                edit_window,
                textvariable=self.edit_name_var,
                width=350,
                height=40,
                corner_radius=10,
                fg_color="#1e1e1e",
                text_color="white"
            ).pack(pady=5)
            
            # Email Field
            ctk.CTkLabel(
                edit_window,
                text="Email:",
                text_color="white"
            ).pack(anchor="w", padx=20)
            
            ctk.CTkEntry(
                edit_window,
                textvariable=self.edit_email_var,
                width=350,
                height=40,
                corner_radius=10,
                fg_color="#1e1e1e",
                text_color="white"
            ).pack(pady=5)
            
            # Bio Field
            ctk.CTkLabel(
                edit_window,
                text="Bio:",
                text_color="white"
            ).pack(anchor="w", padx=20)
            
            ctk.CTkEntry(
                edit_window,
                textvariable=self.edit_bio_var,
                width=350,
                height=40,
                corner_radius=10,
                fg_color="#1e1e1e",
                text_color="white"
            ).pack(pady=5)
            
            # Save Button
            ctk.CTkButton(
                edit_window,
                text="Save Changes",
                command=lambda: self.save_profile_changes(edit_window),
                width=350,
                height=40,
                corner_radius=10,
                fg_color="#6e00ff",
                hover_color="#8a00ff",
                text_color="white"
            ).pack(pady=20)
            
        except Error as e:
            messagebox.showerror("Error", f"Failed to load profile data: {e}")
            edit_window.destroy()

    def change_profile_pic(self, window):
        file_path = filedialog.askopenfilename(
            title="Select Profile Picture",
            filetypes=[("Image Files", "*.png *.jpg *.jpeg")]
        )
        if file_path:
            self.edit_profile_pic_path = file_path
            try:
                image = Image.open(file_path)
                image = image.resize((100, 100))
                self.edit_profile_photo = ImageTk.PhotoImage(image)
                self.edit_profile_pic_label.configure(image=self.edit_profile_photo)
                window.lift()  # Bring window back to front
            except Exception as e:
                messagebox.showerror("Error", f"Failed to load image: {e}")

    def save_profile_changes(self, window):
        name = self.edit_name_var.get()
        email = self.edit_email_var.get()
        bio = self.edit_bio_var.get()
        
        if "@" not in email:
            messagebox.showerror("Error", "Invalid email format.")
            return
            
        try:
            cursor = DatabaseConnection().cursor
            
            # Handle profile picture
            profile_pic_data = None
            if self.edit_profile_pic_path:
                with open(self.edit_profile_pic_path, "rb") as file:
                    profile_pic_data = file.read()
                
                cursor.execute(
                    "UPDATE users SET name = %s, email = %s, bio = %s, profile_pic = %s WHERE user_id = %s",
                    (name, email, bio, profile_pic_data, self.user_id)
                )
            else:
                cursor.execute(
                    "UPDATE users SET name = %s, email = %s, bio = %s WHERE user_id = %s",
                    (name, email, bio, self.user_id)
                )
            
            DatabaseConnection().connection.commit()
            messagebox.showinfo("Success", "Profile updated successfully!")
            
            # Refresh profile page
            if self.current_page == "Profile":
                self.show_page("Profile")
                
            window.destroy()
        except Error as e:
            messagebox.showerror("Error", f"Failed to update profile: {e}")

    def __del__(self):
        """Clean up when window is closed"""
        self.listening = False
        if hasattr(self, 'socket'):
            self.socket.close()


# Run the Application
if __name__ == "__main__":
    login_page = LoginPage()
    login_page.mainloop()