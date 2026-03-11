import customtkinter as ctk
from tkinter import messagebox
import webbrowser
from datetime import datetime
import mysql.connector
from mysql.connector import Error
import bcrypt
from uuid import uuid4
from tkinter import Tk, filedialog
from PIL import Image
import pickle
import socket
import io
import os

# Import classes from codent_final3.py
from codent_final3 import DatabaseConnection, user, Message, Notification, Post, friend_request, Comment

# Set appearance mode and color theme
ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("dark-blue")

# Custom color palettes for different themes
THEMES = {
    "Dark Purple": {
        "DARK_PURPLE": "#2a0a3a",
        "BLACK": "#0a0a0a",
        "PURPLE": "#6a1b9a",
        "LIGHT_PURPLE": "#9c4dcc",
        "WHITE": "#ffffff",
        "GRAY": "#333333"
    },
    "Dark": {
        "DARK_PURPLE": "#1a1a1a",
        "BLACK": "#000000",
        "PURPLE": "#4a4a4a",
        "LIGHT_PURPLE": "#6a6a6a",
        "WHITE": "#ffffff",
        "GRAY": "#2a2a2a"
    },
    "Light": {
        "DARK_PURPLE": "#f0f0f0",
        "BLACK": "#ffffff",
        "PURPLE": "#7a7a7a",
        "LIGHT_PURPLE": "#9a9a9a",
        "WHITE": "#000000",
        "GRAY": "#e0e0e0"
    }
}

def select_image():
    """Simple function to let user pick an image file"""
    root = Tk()
    root.withdraw()
    root.attributes('-topmost', True)
    file_path = filedialog.askopenfilename(
        title="Select an Image",
        filetypes=[("Image Files", "*.jpg *.jpeg *.png *.bmp *.gif")]
    )
    root.destroy()
    return file_path if file_path else None

class SalfaApp(ctk.CTk):
    def __init__(self):
        super().__init__()
        
        # Configure window
        self.title("Salfa")
        self.geometry("1200x700")
        self.resizable(True, True)
        
        # Current theme
        self.current_theme = "Dark Purple"
        self.colors = THEMES[self.current_theme]
        self.configure(fg_color=self.colors["BLACK"])
        
        # Create main container
        self.main_container = ctk.CTkFrame(self, corner_radius=0, fg_color=self.colors["BLACK"])
        self.main_container.pack(fill="both", expand=True)
        
        # Initialize database connection
        try:
            self.db = DatabaseConnection()
            self.conn = self.db.connection
            self.cursor = self.db.cursor
        except Error as e:
            messagebox.showerror("Error", f"Failed to connect to database: {e}")
            self.destroy()
            return
        
        # Current user (instance of user class)
        self.current_user = None
        
        # Notification settings
        self.notify_posts_var = ctk.BooleanVar(value=True)
        self.notify_messages_var = ctk.BooleanVar(value=True)
        self.notify_requests_var = ctk.BooleanVar(value=True)
        
        # Show create account page first
        self.show_create_account_page()
    
    def update_theme(self):
        """Update the application's colors based on the current theme"""
        self.colors = THEMES[self.current_theme]
        self.configure(fg_color=self.colors["BLACK"])
        if hasattr(self, 'main_container'):
            self.main_container.configure(fg_color=self.colors["BLACK"])
        if hasattr(self, 'sidebar'):
            self.sidebar.configure(fg_color=self.colors["DARK_PURPLE"])
        if hasattr(self, 'content_frame'):
            self.content_frame.configure(fg_color=self.colors["BLACK"])
        # Refresh current page
        if hasattr(self, 'content_frame'):
            if self.home_btn._state == "disabled":
                self.show_home()
            elif self.profile_btn._state == "disabled":
                self.show_profile()
            elif self.settings_btn._state == "disabled":
                self.show_settings()
            elif self.friends_btn._state == "disabled":
                self.show_friends()
            elif self.messages_btn._state == "disabled":
                self.show_messages()
            elif self.info_btn._state == "disabled":
                self.show_information()
    
    def show_create_account_page(self):
        # Clear main container
        for widget in self.main_container.winfo_children():
            widget.destroy()
        
        # Create background frame
        self.background_frame = ctk.CTkFrame(self.main_container, corner_radius=0, fg_color=self.colors["BLACK"])
        self.background_frame.pack(fill="both", expand=True)
        
        # Left side - Image/Logo
        self.left_frame = ctk.CTkFrame(self.background_frame, fg_color=self.colors["DARK_PURPLE"])
        self.left_frame.pack(side="left", fill="both", expand=True, padx=0, pady=0)
        
        # Logo placeholder
        self.logo = ctk.CTkLabel(self.left_frame, text="Salfa", font=("Arial", 48, "bold"), 
                                text_color=self.colors["LIGHT_PURPLE"])
        self.logo.pack(pady=(150, 50))
        
        # Version text
        self.version_label = ctk.CTkLabel(self.left_frame, text="v1.0.0", font=("Arial", 10),
                                        text_color=self.colors["WHITE"])
        self.version_label.pack(side="bottom", pady=10)
        
        # Right side - Signup Form
        self.right_frame = ctk.CTkFrame(self.background_frame, fg_color=self.colors["GRAY"], width=300)
        self.right_frame.pack(side="right", fill="y", padx=0, pady=0)
        
        # Signup form elements
        self.signup_label = ctk.CTkLabel(self.right_frame, text="Create Account", 
                                      font=("Arial", 24, "bold"), text_color=self.colors["WHITE"])
        self.signup_label.pack(pady=(40, 20))
        
        # Name entry
        self.new_name_label = ctk.CTkLabel(self.right_frame, text="Name", 
                                          font=("Arial", 12), anchor="w", text_color=self.colors["WHITE"])
        self.new_name_label.pack(fill="x", padx=40, pady=(0, 5))
        self.new_name_entry = ctk.CTkEntry(self.right_frame, placeholder_text="Enter your name", 
                                          width=220, fg_color=self.colors["BLACK"], border_color=self.colors["PURPLE"],
                                          text_color=self.colors["WHITE"])
        self.new_name_entry.pack(pady=(0, 15))
        
        # Email entry
        self.email_label = ctk.CTkLabel(self.right_frame, text="Email", 
                                       font=("Arial", 12), anchor="w", text_color=self.colors["WHITE"])
        self.email_label.pack(fill="x", padx=40, pady=(0, 5))
        self.email_entry = ctk.CTkEntry(self.right_frame, placeholder_text="Enter your email", 
                                      width=220, fg_color=self.colors["BLACK"], border_color=self.colors["PURPLE"],
                                      text_color=self.colors["WHITE"])
        self.email_entry.pack(pady=(0, 15))
        
        # Password entry
        self.new_password_label = ctk.CTkLabel(self.right_frame, text="Password", 
                                             font=("Arial", 12), anchor="w", text_color=self.colors["WHITE"])
        self.new_password_label.pack(fill="x", padx=40, pady=(0, 5))
        self.new_password_entry = ctk.CTkEntry(self.right_frame, placeholder_text="Create a password", 
                                             show="•", width=220, fg_color=self.colors["BLACK"], border_color=self.colors["PURPLE"],
                                             text_color=self.colors["WHITE"])
        self.new_password_entry.pack(pady=(0, 15))
        
        # Confirm Password entry
        self.confirm_password_label = ctk.CTkLabel(self.right_frame, text="Confirm Password", 
                                                 font=("Arial", 12), anchor="w", text_color=self.colors["WHITE"])
        self.confirm_password_label.pack(fill="x", padx=40, pady=(0, 5))
        self.confirm_password_entry = ctk.CTkEntry(self.right_frame, placeholder_text="Confirm your password", 
                                                 show="•", width=220, fg_color=self.colors["BLACK"], border_color=self.colors["PURPLE"],
                                                 text_color=self.colors["WHITE"])
        self.confirm_password_entry.pack(pady=(0, 20))
        
        # Profile picture
        self.profile_picture_label = ctk.CTkLabel(self.right_frame, text="Profile Picture", 
                                                font=("Arial", 12), anchor="w", text_color=self.colors["WHITE"])
        self.profile_picture_label.pack(fill="x", padx=40, pady=(0, 5))
        self.profile_picture_button = ctk.CTkButton(self.right_frame, text="Select Image", 
                                                  command=lambda: self.select_profile_picture(),
                                                  fg_color=self.colors["PURPLE"], hover_color=self.colors["LIGHT_PURPLE"],
                                                  text_color=self.colors["WHITE"], width=220)
        self.profile_picture_button.pack(pady=(0, 15))
        self.profile_picture_path = None
        
        # Bio
        self.bio_label = ctk.CTkLabel(self.right_frame, text="Bio", 
                                     font=("Arial", 12), anchor="w", text_color=self.colors["WHITE"])
        self.bio_label.pack(fill="x", padx=40, pady=(0, 5))
        self.bio_entry = ctk.CTkTextbox(self.right_frame, height=60, fg_color=self.colors["BLACK"],
                                       border_color=self.colors["PURPLE"], text_color=self.colors["WHITE"])
        self.bio_entry.pack(pady=(0, 15))
        
        # Terms checkbox
        self.terms_check = ctk.CTkCheckBox(self.right_frame, 
                                         text="I agree to the Terms and Conditions",
                                         text_color=self.colors["WHITE"], fg_color=self.colors["PURPLE"], hover_color=self.colors["LIGHT_PURPLE"])
        self.terms_check.pack(pady=(10, 20))
        
        # Signup button
        self.signup_button = ctk.CTkButton(self.right_frame, text="Create Account", 
                                          command=self.create_account, 
                                          width=220, height=40, font=("Arial", 14, "bold"),
                                          fg_color=self.colors["PURPLE"], hover_color=self.colors["LIGHT_PURPLE"], text_color=self.colors["WHITE"])
        self.signup_button.pack(pady=(0, 15))
        
        # Already have account link
        self.login_link = ctk.CTkButton(self.right_frame, text="Already have an account? Sign In", 
                                      command=self.show_login_page, 
                                      fg_color="transparent", hover_color=self.colors["GRAY"], 
                                      text_color=self.colors["LIGHT_PURPLE"], width=220)
        self.login_link.pack(pady=(0, 30))
        
        # Footer
        self.footer_frame = ctk.CTkFrame(self.right_frame, fg_color="transparent")
        self.footer_frame.pack(side="bottom", fill="x", pady=20)
        
        self.terms_link = ctk.CTkButton(self.footer_frame, text="Terms of Service", 
                                      command=lambda: webbrowser.open("https://example.com/terms"), 
                                      fg_color="transparent", hover=False, text_color="gray")
        self.terms_link.pack(side="left", padx=5)
        
        self.privacy_link = ctk.CTkButton(self.footer_frame, text="Privacy Policy", 
                                        command=lambda: webbrowser.open("https://example.com/privacy"), 
                                        fg_color="transparent", hover=False, text_color="gray")
        self.privacy_link.pack(side="left", padx=5)
    
    def select_profile_picture(self):
        self.profile_picture_path = select_image()
        if self.profile_picture_path:
            self.profile_picture_button.configure(text="Image Selected")
    
    def show_login_page(self):
        # Clear main container
        for widget in self.main_container.winfo_children():
            widget.destroy()
        
        # Create background frame
        self.background_frame = ctk.CTkFrame(self.main_container, corner_radius=0, fg_color=self.colors["BLACK"])
        self.background_frame.pack(fill="both", expand=True)
        
        # Left side - Image/Logo
        self.left_frame = ctk.CTkFrame(self.background_frame, fg_color=self.colors["DARK_PURPLE"])
        self.left_frame.pack(side="left", fill="both", expand=True, padx=0, pady=0)
        
        # Logo placeholder
        self.logo = ctk.CTkLabel(self.left_frame, text="Salfa", font=("Arial", 48, "bold"), 
                                text_color=self.colors["LIGHT_PURPLE"])
        self.logo.pack(pady=(150, 50))
        
        # Version text
        self.version_label = ctk.CTkLabel(self.left_frame, text="v1.0.0", font=("Arial", 10),
                                        text_color=self.colors["WHITE"])
        self.version_label.pack(side="bottom", pady=10)
        
        # Right side - Login Form
        self.right_frame = ctk.CTkFrame(self.background_frame, fg_color=self.colors["GRAY"], width=300)
        self.right_frame.pack(side="right", fill="y", padx=0, pady=0)
        
        # Login form elements
        self.login_label = ctk.CTkLabel(self.right_frame, text="Sign In", 
                                      font=("Arial", 24, "bold"), text_color=self.colors["WHITE"])
        self.login_label.pack(pady=(60, 30))
        
        # Email entry
        self.email_label = ctk.CTkLabel(self.right_frame, text="Email", 
                                       font=("Arial", 12), anchor="w", text_color=self.colors["WHITE"])
        self.email_label.pack(fill="x", padx=40, pady=(0, 5))
        self.email_entry = ctk.CTkEntry(self.right_frame, placeholder_text="Enter your email", 
                                       width=220, fg_color=self.colors["BLACK"], border_color=self.colors["PURPLE"],
                                       text_color=self.colors["WHITE"])
        self.email_entry.pack(pady=(0, 20))
        
        # Password entry
        self.password_label = ctk.CTkLabel(self.right_frame, text="Password", 
                                          font=("Arial", 12), anchor="w", text_color=self.colors["WHITE"])
        self.password_label.pack(fill="x", padx=40, pady=(0, 5))
        self.password_entry = ctk.CTkEntry(self.right_frame, placeholder_text="Enter your password", 
                                         show="•", width=220, fg_color=self.colors["BLACK"], border_color=self.colors["PURPLE"],
                                         text_color=self.colors["WHITE"])
        self.password_entry.pack(pady=(0, 10))
        
        # Remember me checkbox
        self.remember_me = ctk.CTkCheckBox(self.right_frame, text="Remember me",
                                          text_color=self.colors["WHITE"], fg_color=self.colors["PURPLE"], hover_color=self.colors["LIGHT_PURPLE"])
        self.remember_me.pack(pady=(10, 20))
        
        # Login button
        self.login_button = ctk.CTkButton(self.right_frame, text="Sign In", command=self.login, 
                                        width=220, height=40, font=("Arial", 14, "bold"),
                                        fg_color=self.colors["PURPLE"], hover_color=self.colors["LIGHT_PURPLE"], text_color=self.colors["WHITE"])
        self.login_button.pack(pady=(0, 20))
        
        # Create account link
        self.signup_link = ctk.CTkButton(self.right_frame, text="Don't have an account? Sign Up", 
                                       command=self.show_create_account_page, 
                                       fg_color="transparent", hover_color=self.colors["GRAY"], 
                                       text_color=self.colors["LIGHT_PURPLE"], width=220)
        self.signup_link.pack(pady=(0, 30))
        
        # Footer
        self.footer_frame = ctk.CTkFrame(self.right_frame, fg_color="transparent")
        self.footer_frame.pack(side="bottom", fill="x", pady=20)
        
        self.terms_link = ctk.CTkButton(self.footer_frame, text="Terms of Service", 
                                      command=lambda: webbrowser.open("https://example.com/terms"), 
                                      fg_color="transparent", hover=False, text_color="gray")
        self.terms_link.pack(side="left", padx=5)
        
        self.privacy_link = ctk.CTkButton(self.footer_frame, text="Privacy Policy", 
                                        command=lambda: webbrowser.open("https://example.com/privacy"), 
                                        fg_color="transparent", hover=False, text_color="gray")
        self.privacy_link.pack(side="left", padx=5)
    
    def create_account(self):
        name = self.new_name_entry.get().strip()
        email = self.email_entry.get().strip()
        password = self.new_password_entry.get()
        confirm_password = self.confirm_password_entry.get()
        bio = self.bio_entry.get("1.0", "end-1c").strip()
        profile_picture = self.profile_picture_path
        
        if not all([name, email, password, confirm_password, bio]):
            messagebox.showerror("Error", "Please fill in all fields")
            return
        
        if password != confirm_password:
            messagebox.showerror("Error", "Passwords do not match")
            return
        
        if not self.terms_check.get():
            messagebox.showerror("Error", "You must agree to the terms and conditions")
            return
        
        new_user = user()
        new_user.name = name
        new_user.email = email
        new_user.password_hash = password
        new_user.profile_picture = profile_picture or ""
        new_user.bio = bio
        
        user_id = new_user.create_profile()
        if user_id:
            self.current_user = new_user
            messagebox.showinfo("Success", "Account created successfully!")
            self.show_information()
        else:
            messagebox.showerror("Error", "Failed to create account. Email may already exist.")
    
    def login(self):
        email = self.email_entry.get().strip()
        password = self.password_entry.get()
        
        if not email or not password:
            messagebox.showerror("Error", "Please enter both email and password")
            return
        
        new_user = user()
        new_user.email = email
        if new_user.login():
            self.current_user = new_user
            messagebox.showinfo("Success", f"Welcome back, {self.current_user.name}!")
            self.show_information()
        else:
            messagebox.showerror("Error", "Invalid email or password")
    
    def show_information(self):
        # Clear main container
        for widget in self.main_container.winfo_children():
            widget.destroy()
        
        # Create sidebar
        self.sidebar = ctk.CTkFrame(self.main_container, width=200, corner_radius=0, fg_color=self.colors["DARK_PURPLE"])
        self.sidebar.pack(side="left", fill="y", padx=0, pady=0)
        
        # Sidebar logo
        self.sidebar_logo = ctk.CTkLabel(self.sidebar, text="Salfa", font=("Arial", 20, "bold"),
                                        text_color=self.colors["LIGHT_PURPLE"])
        self.sidebar_logo.pack(pady=(20, 40), padx=10)
        
        # Sidebar buttons
        self.info_btn = ctk.CTkButton(self.sidebar, text="Information", 
                                     command=self.show_information,
                                     fg_color="transparent", hover_color=self.colors["PURPLE"],
                                     text_color=self.colors["WHITE"], anchor="w")
        self.info_btn.pack(fill="x", padx=10, pady=5)
        self.info_btn.configure(state="disabled")
        
        self.home_btn = ctk.CTkButton(self.sidebar, text="Home", 
                                     command=self.show_home,
                                     fg_color="transparent", hover_color=self.colors["PURPLE"],
                                     text_color=self.colors["WHITE"], anchor="w")
        self.home_btn.pack(fill="x", padx=10, pady=5)
        
        self.profile_btn = ctk.CTkButton(self.sidebar, text="Profile", 
                                       command=self.show_profile,
                                       fg_color="transparent", hover_color=self.colors["PURPLE"],
                                       text_color=self.colors["WHITE"], anchor="w")
        self.profile_btn.pack(fill="x", padx=10, pady=5)
        
        self.messages_btn = ctk.CTkButton(self.sidebar, text="Messages", 
                                        command=self.show_messages,
                                        fg_color="transparent", hover_color=self.colors["PURPLE"],
                                        text_color=self.colors["WHITE"], anchor="w")
        self.messages_btn.pack(fill="x", padx=10, pady=5)
        
        self.friends_btn = ctk.CTkButton(self.sidebar, text="Friends", 
                                       command=self.show_friends,
                                       fg_color="transparent", hover_color=self.colors["PURPLE"],
                                       text_color=self.colors["WHITE"], anchor="w")
        self.friends_btn.pack(fill="x", padx=10, pady=5)
        
        self.settings_btn = ctk.CTkButton(self.sidebar, text="Settings", 
                                        command=self.show_settings,
                                        fg_color="transparent", hover_color=self.colors["PURPLE"],
                                        text_color=self.colors["WHITE"], anchor="w")
        self.settings_btn.pack(fill="x", padx=10, pady=5)
        
        self.logout_btn = ctk.CTkButton(self.sidebar, text="Logout", 
                                      command=self.show_login_page,
                                      fg_color=self.colors["PURPLE"], hover_color=self.colors["LIGHT_PURPLE"],
                                      text_color=self.colors["WHITE"])
        self.logout_btn.pack(side="bottom", fill="x", padx=10, pady=20)
        
        # Main content area
        self.content_frame = ctk.CTkFrame(self.main_container, corner_radius=0, fg_color=self.colors["BLACK"])
        self.content_frame.pack(side="right", fill="both", expand=True, padx=0, pady=0)
        
        # Information content
        self.info_label = ctk.CTkLabel(self.content_frame, text="Information",
                                      font=("Arial", 24, "bold"), text_color=self.colors["WHITE"])
        self.info_label.pack(pady=40)
        
        # Welcome message
        if self.current_user:
            welcome_msg = f"Welcome, {self.current_user.name}! This is the Information page."
            self.welcome_label = ctk.CTkLabel(self.content_frame, text=welcome_msg,
                                            font=("Arial", 16), text_color=self.colors["LIGHT_PURPLE"])
            self.welcome_label.pack(pady=(0, 40))
        
        # Stats cards
        self.stats_frame = ctk.CTkFrame(self.content_frame, fg_color="transparent")
        self.stats_frame.pack(fill="x", padx=20, pady=10)
        
        # Project count (placeholder)
        self.stat_card1 = ctk.CTkFrame(self.stats_frame, width=200, height=100, 
                                      fg_color=self.colors["DARK_PURPLE"], corner_radius=10)
        self.stat_card1.pack_propagate(False)
        self.stat_card1.pack(side="left", padx=10, pady=10)
        ctk.CTkLabel(self.stat_card1, text="Your Posts", 
                    font=("Arial", 14), text_color=self.colors["WHITE"]).pack(pady=(15, 5))
        self.cursor.execute("SELECT COUNT(*) FROM posts WHERE user_id = %s", (self.current_user.user_id,))
        post_count = self.cursor.fetchone()[0]
        ctk.CTkLabel(self.stat_card1, text=str(post_count), 
                    font=("Arial", 24, "bold"), text_color=self.colors["LIGHT_PURPLE"]).pack()
        
        # Friends count
        self.stat_card2 = ctk.CTkFrame(self.stats_frame, width=200, height=100, 
                                      fg_color=self.colors["DARK_PURPLE"], corner_radius=10)
        self.stat_card2.pack_propagate(False)
        self.stat_card2.pack(side="left", padx=10, pady=10)
        ctk.CTkLabel(self.stat_card2, text="Friends", 
                    font=("Arial", 14), text_color=self.colors["WHITE"]).pack(pady=(15, 5))
        self.cursor.execute("SELECT COUNT(*) FROM friends WHERE user_id = %s", (self.current_user.user_id,))
        friend_count = self.cursor.fetchone()[0]
        ctk.CTkLabel(self.stat_card2, text=str(friend_count), 
                    font=("Arial", 24, "bold"), text_color=self.colors["LIGHT_PURPLE"]).pack()
        
        # Notifications count
        self.stat_card3 = ctk.CTkFrame(self.stats_frame, width=200, height=100, 
                                      fg_color=self.colors["DARK_PURPLE"], corner_radius=10)
        self.stat_card3.pack_propagate(False)
        self.stat_card3.pack(side="left", padx=10, pady=10)
        ctk.CTkLabel(self.stat_card3, text="Notifications", 
                    font=("Arial", 14), text_color=self.colors["WHITE"]).pack(pady=(15, 5))
        notification = Notification()
        notification.user_id = self.current_user.user_id
        notifications = notification.get_notifications()
        ctk.CTkLabel(self.stat_card3, text=str(len(notifications)), 
                    font=("Arial", 24, "bold"), text_color=self.colors["LIGHT_PURPLE"]).pack()
        
        # Recent activity
        self.activity_frame = ctk.CTkFrame(self.content_frame, fg_color=self.colors["DARK_PURPLE"], corner_radius=10)
        self.activity_frame.pack(fill="both", expand=True, padx=20, pady=20)
        
        ctk.CTkLabel(self.activity_frame, text="Recent Activity", 
                    font=("Arial", 16, "bold"), text_color=self.colors["WHITE"]).pack(pady=10, anchor="w", padx=10)
        
        # Fetch recent notifications as activities
        for notif in notifications[:5]:  # Limit to 5 recent activities
            activity = f"{notif[2]}: {notif[3]}"  # Type: Message
            ctk.CTkLabel(self.activity_frame, text=f"• {activity}", 
                        text_color=self.colors["WHITE"], anchor="w").pack(fill="x", padx=20, pady=2)
    
    def show_home(self):
        # Clear main content
        for widget in self.content_frame.winfo_children():
            widget.destroy()
        
        # Enable all sidebar buttons and disable Home
        for btn in [self.info_btn, self.profile_btn, self.messages_btn, self.friends_btn, self.settings_btn]:
            btn.configure(state="normal")
        self.home_btn.configure(state="disabled")
        
        # Home content
        self.home_label = ctk.CTkLabel(self.content_frame, text="Home",
                                      font=("Arial", 24, "bold"), text_color=self.colors["WHITE"])
        self.home_label.pack(pady=40)
        
        # Post creation area
        self.post_frame = ctk.CTkFrame(self.content_frame, fg_color=self.colors["DARK_PURPLE"], corner_radius=10)
        self.post_frame.pack(fill="x", padx=20, pady=10)
        
        self.post_entry = ctk.CTkTextbox(self.post_frame, height=100, fg_color=self.colors["BLACK"],
                                       text_color=self.colors["WHITE"], border_color=self.colors["PURPLE"])
        self.post_entry.pack(padx=10, pady=10, fill="x")
        
        self.post_image_button = ctk.CTkButton(self.post_frame, text="Select Image", 
                                             command=lambda: self.select_post_image(),
                                             fg_color=self.colors["PURPLE"], hover_color=self.colors["LIGHT_PURPLE"],
                                             text_color=self.colors["WHITE"])
        self.post_image_button.pack(side="left", padx=10, pady=10)
        self.post_image_path = None
        
        self.post_button = ctk.CTkButton(self.post_frame, text="Post",
                                       command=self.create_post,
                                       fg_color=self.colors["PURPLE"], hover_color=self.colors["LIGHT_PURPLE"],
                                       text_color=self.colors["WHITE"])
        self.post_button.pack(side="left", padx=10, pady=10)
        
        # Posts display
        self.posts_container = ctk.CTkScrollableFrame(self.content_frame, fg_color=self.colors["DARK_PURPLE"])
        self.posts_container.pack(fill="both", expand=True, padx=20, pady=10)
        
        self.update_posts_display()
    
    def select_post_image(self):
        self.post_image_path = select_image()
        if self.post_image_path:
            self.post_image_button.configure(text="Image Selected")
    
    def create_post(self):
        content = self.post_entry.get("1.0", "end-1c").strip()
        if not content and not self.post_image_path:
            messagebox.showerror("Error", "Post cannot be empty")
            return
        
        post = Post()
        if self.post_image_path:
            post.create_image_post(self.current_user, self.post_image_path)
        else:
            post.create_text_post(self.current_user, content)
        
        if self.notify_posts_var.get():
            notification = Notification()
            notification.send_notification(self.current_user.name, "post", content or f"Image: {os.path.basename(self.post_image_path)}")
        
        self.post_entry.delete("1.0", "end")
        self.post_image_path = None
        self.post_image_button.configure(text="Select Image")
        self.update_posts_display()
    
    def update_posts_display(self):
        # Clear current posts
        for widget in self.posts_container.winfo_children():
            widget.destroy()
        
        # Fetch posts from database
        self.cursor.execute("SELECT post_id, user_id, content, created_at FROM posts ORDER BY created_at DESC")
        posts = self.cursor.fetchall()
        
        for post in posts:
            post_id, user_id, content, created_at = post
            self.cursor.execute("SELECT name FROM users WHERE user_id = %s", (user_id,))
            username = self.cursor.fetchone()[0]
            
            post_frame = ctk.CTkFrame(self.posts_container, fg_color=self.colors["BLACK"], corner_radius=5)
            post_frame.pack(fill="x", padx=10, pady=5)
            
            ctk.CTkLabel(post_frame, text=f"{username} • {created_at}",
                        font=("Arial", 12), text_color=self.colors["LIGHT_PURPLE"]).pack(anchor="w", padx=10, pady=5)
            ctk.CTkLabel(post_frame, text=content,
                        font=("Arial", 14), text_color=self.colors["WHITE"], wraplength=800).pack(anchor="w", padx=10, pady=5)
            
            # Like and Comment buttons
            button_frame = ctk.CTkFrame(post_frame, fg_color="transparent")
            button_frame.pack(fill="x", padx=10, pady=5)
            
            like_button = ctk.CTkButton(button_frame, text="Like", 
                                      command=lambda pid=post_id: self.like_post(pid),
                                      fg_color=self.colors["PURPLE"], hover_color=self.colors["LIGHT_PURPLE"],
                                      text_color=self.colors["WHITE"], width=100)
            like_button.pack(side="left", padx=5)
            
            comment_button = ctk.CTkButton(button_frame, text="Comment", 
                                         command=lambda pid=post_id: self.show_comment_dialog(pid),
                                         fg_color=self.colors["PURPLE"], hover_color=self.colors["LIGHT_PURPLE"],
                                         text_color=self.colors["WHITE"], width=100)
            comment_button.pack(side="left", padx=5)
            
            if username == self.current_user.name:
                delete_button = ctk.CTkButton(button_frame, text="Delete", 
                                            command=lambda pid=post_id: self.delete_post(pid),
                                            fg_color=self.colors["PURPLE"], hover_color=self.colors["LIGHT_PURPLE"],
                                            text_color=self.colors["WHITE"], width=100)
                delete_button.pack(side="left", padx=5)
            
            # Display likes
            self.cursor.execute("SELECT COUNT(*) FROM post_likes WHERE post_id = %s", (post_id,))
            like_count = self.cursor.fetchone()[0]
            ctk.CTkLabel(post_frame, text=f"{like_count} Likes",
                        font=("Arial", 12), text_color=self.colors["LIGHT_PURPLE"]).pack(anchor="w", padx=10, pady=2)
            
            # Display comments
            self.cursor.execute("SELECT user_id, content FROM comments WHERE post_id = %s", (post_id,))
            comments = self.cursor.fetchall()
            for comment in comments:
                c_user_id, c_content = comment
                self.cursor.execute("SELECT name FROM users WHERE user_id = %s", (c_user_id,))
                c_username = self.cursor.fetchone()[0]
                ctk.CTkLabel(post_frame, text=f"{c_username}: {c_content}",
                            font=("Arial", 12), text_color=self.colors["WHITE"], wraplength=700).pack(anchor="w", padx=20, pady=2)
    
    def like_post(self, post_id):
        post = Post()
        post.post_id = post_id
        post.user = self.current_user
        post.like(self.current_user)
        self.update_posts_display()
    
    def show_comment_dialog(self, post_id):
        dialog = ctk.CTkToplevel(self)
        dialog.title("Add Comment")
        dialog.geometry("400x200")
        
        ctk.CTkLabel(dialog, text="Enter your comment:", text_color=self.colors["WHITE"]).pack(pady=10)
        comment_entry = ctk.CTkEntry(dialog, width=300, fg_color=self.colors["BLACK"],
                                    border_color=self.colors["PURPLE"], text_color=self.colors["WHITE"])
        comment_entry.pack(pady=10)
        
        def submit_comment():
            content = comment_entry.get().strip()
            if content:
                comment = Comment(post_id=post_id)
                comment.comment(self.current_user, content, post_id)
                if self.notify_posts_var.get():
                    notification = Notification()
                    notification.send_notification(self.current_user.name, "comment", content)
                self.update_posts_display()
                dialog.destroy()
            else:
                messagebox.showerror("Error", "Comment cannot be empty")
        
        ctk.CTkButton(dialog, text="Submit", command=submit_comment,
                     fg_color=self.colors["PURPLE"], hover_color=self.colors["LIGHT_PURPLE"],
                     text_color=self.colors["WHITE"]).pack(pady=10)
    
    def delete_post(self, post_id):
        if messagebox.askyesno("Confirm", "Are you sure you want to delete this post?"):
            post = Post()
            post.post_id = post_id
            if post.delete_post():
                self.update_posts_display()
    
    def show_messages(self):
        # Clear main content
        for widget in self.content_frame.winfo_children():
            widget.destroy()
        
        # Enable all sidebar buttons and disable Messages
        for btn in [self.info_btn, self.home_btn, self.profile_btn, self.friends_btn, self.settings_btn]:
            btn.configure(state="normal")
        self.messages_btn.configure(state="disabled")
        
        # Messages content
        self.messages_label = ctk.CTkLabel(self.content_frame, text="Messages",
                                         font=("Arial", 24, "bold"), text_color=self.colors["WHITE"])
        self.messages_label.pack(pady=40)
        
        # Friend selection
        self.friend_select_frame = ctk.CTkFrame(self.content_frame, fg_color=self.colors["DARK_PURPLE"], corner_radius=10)
        self.friend_select_frame.pack(fill="x", padx=20, pady=10)
        
        self.cursor.execute("SELECT friend_id FROM friends WHERE user_id = %s", (self.current_user.user_id,))
        friend_ids = [row[0] for row in self.cursor.fetchall()]
        friend_names = []
        for fid in friend_ids:
            self.cursor.execute("SELECT name FROM users WHERE user_id = %s", (fid,))
            friend_names.append(self.cursor.fetchone()[0])
        
        self.friend_var = ctk.StringVar()
        self.friend_dropdown = ctk.CTkOptionMenu(self.friend_select_frame, variable=self.friend_var,
                                               values=friend_names or ["No friends yet"],
                                               fg_color=self.colors["PURPLE"], button_color=self.colors["LIGHT_PURPLE"],
                                               text_color=self.colors["WHITE"])
        self.friend_dropdown.pack(side="left", padx=10, pady=10)
        
        self.refresh_button = ctk.CTkButton(self.friend_select_frame, text="Refresh",
                                         command=self.update_messages_display,
                                         fg_color=self.colors["PURPLE"], hover_color=self.colors["LIGHT_PURPLE"],
                                         text_color=self.colors["WHITE"])
        self.refresh_button.pack(side="left", padx=10, pady=10)
        
        # Message display
        self.messages_container = ctk.CTkScrollableFrame(self.content_frame, fg_color=self.colors["DARK_PURPLE"])
        self.messages_container.pack(fill="both", expand=True, padx=20, pady=10)
        
        # Message input
        self.message_input_frame = ctk.CTkFrame(self.content_frame, fg_color=self.colors["DARK_PURPLE"], corner_radius=10)
        self.message_input_frame.pack(fill="x", padx=20, pady=10)
        
        self.message_entry = ctk.CTkEntry(self.message_input_frame, placeholder_text="Type a message...",
                                        fg_color=self.colors["BLACK"], border_color=self.colors["PURPLE"],
                                        text_color=self.colors["WHITE"], width=600)
        self.message_entry.pack(side="left", padx=10, pady=10)
        
        self.message_image_button = ctk.CTkButton(self.message_input_frame, text="Select Image",
                                                command=lambda: self.select_message_image(),
                                                fg_color=self.colors["PURPLE"], hover_color=self.colors["LIGHT_PURPLE"],
                                                text_color=self.colors["WHITE"])
        self.message_image_button.pack(side="left", padx=10, pady=10)
        self.message_image_path = None
        
        self.send_button = ctk.CTkButton(self.message_input_frame, text="Send",
                                       command=self.send_message,
                                       fg_color=self.colors["PURPLE"], hover_color=self.colors["LIGHT_PURPLE"],
                                       text_color=self.colors["WHITE"])
        self.send_button.pack(side="left", padx=10, pady=10)
        
        self.update_messages_display()
    
    def select_message_image(self):
        self.message_image_path = select_image()
        if self.message_image_path:
            self.message_image_button.configure(text="Image Selected")
    
    def send_message(self):
        recipient = self.friend_var.get()
        if recipient == "No friends yet":
            messagebox.showerror("Error", "Please select a valid friend to message")
            return
        
        content = self.message_entry.get().strip()
        if not content and not self.message_image_path:
            messagebox.showerror("Error", "Message cannot be empty")
            return
        
        message = Message()
        success = False
        if self.message_image_path:
            success = message.send_Message(self.current_user.name, recipient, self.message_image_path)
        else:
            success = message.send_Message(self.current_user.name, recipient)
        
        if success and self.notify_messages_var.get():
            notification = Notification()
            notification.send_notification(recipient, "message", content or f"Image: {os.path.basename(self.message_image_path)}")
        
        self.message_entry.delete(0, "end")
        self.message_image_path = None
        self.message_image_button.configure(text="Select Image")
        self.update_messages_display()
    
    def update_messages_display(self):
        # Clear current messages
        for widget in self.messages_container.winfo_children():
            widget.destroy()
        
        recipient = self.friend_var.get()
        if recipient == "No friends yet":
            return
        
        messages = Message.get_conversation(self.current_user.name, recipient)
        for msg in messages:
            message_id, sender_id, receiver_id, content, created_at = msg
            self.cursor.execute("SELECT name FROM users WHERE user_id = %s", (sender_id,))
            sender_name = self.cursor.fetchone()[0]
            
            align = "e" if sender_name == self.current_user.name else "w"
            fg_color = self.colors["PURPLE"] if sender_name == self.current_user.name else self.colors["GRAY"]
            
            msg_frame = ctk.CTkFrame(self.messages_container, fg_color=fg_color, corner_radius=5)
            msg_frame.pack(fill="x", padx=50, pady=5, anchor=align)
            
            ctk.CTkLabel(msg_frame, text=f"{sender_name} • {created_at}",
                        font=("Arial", 12), text_color=self.colors["LIGHT_PURPLE"]).pack(anchor=align, padx=10, pady=5)
            ctk.CTkLabel(msg_frame, text=content,
                        font=("Arial", 14), text_color=self.colors["WHITE"], wraplength=600).pack(anchor=align, padx=10, pady=5)
            
            if sender_name == self.current_user.name:
                delete_button = ctk.CTkButton(msg_frame, text="Delete",
                                            command=lambda mid=message_id: self.delete_message(mid),
                                            fg_color=self.colors["PURPLE"], hover_color=self.colors["LIGHT_PURPLE"],
                                            text_color=self.colors["WHITE"], width=100)
                delete_button.pack(anchor=align, padx=10, pady=5)
    
    def delete_message(self, message_id):
        if messagebox.askyesno("Confirm", "Are you sure you want to delete this message?"):
            self.cursor.execute("DELETE FROM messages WHERE message_id = %s", (message_id,))
            self.conn.commit()
            self.update_messages_display()
    
    def show_friends(self):
        # Clear main content
        for widget in self.content_frame.winfo_children():
            widget.destroy()
        
        # Enable all sidebar buttons and disable Friends
        for btn in [self.info_btn, self.home_btn, self.profile_btn, self.messages_btn, self.settings_btn]:
            btn.configure(state="normal")
        self.friends_btn.configure(state="disabled")
        
        # Friends content
        self.friends_label = ctk.CTkLabel(self.content_frame, text="Friends",
                                        font=("Arial", 24, "bold"), text_color=self.colors["WHITE"])
        self.friends_label.pack(pady=40)
        
        # Add friend section
        self.add_friend_frame = ctk.CTkFrame(self.content_frame, fg_color=self.colors["DARK_PURPLE"], corner_radius=10)
        self.add_friend_frame.pack(fill="x", padx=20, pady=10)
        
        self.add_friend_entry = ctk.CTkEntry(self.add_friend_frame, placeholder_text="Enter username to send friend request",
                                           fg_color=self.colors["BLACK"], border_color=self.colors["PURPLE"],
                                           text_color=self.colors["WHITE"])
        self.add_friend_entry.pack(side="left", padx=10, pady=10)
        
        self.add_friend_button = ctk.CTkButton(self.add_friend_frame, text="Send Request",
                                            command=self.send_friend_request,
                                            fg_color=self.colors["PURPLE"], hover_color=self.colors["LIGHT_PURPLE"],
                                            text_color=self.colors["WHITE"])
        self.add_friend_button.pack(side="left", padx=10, pady=10)
        
        # Friend requests
        self.requests_frame = ctk.CTkFrame(self.content_frame, fg_color=self.colors["DARK_PURPLE"], corner_radius=10)
        self.requests_frame.pack(fill="x", padx=20, pady=10)
        
        ctk.CTkLabel(self.requests_frame, text="Friend Requests",
                    font=("Arial", 16, "bold"), text_color=self.colors["WHITE"]).pack(anchor="w", padx=10, pady=5)
        
        self.update_friend_requests_display()
        
        # Friends list
        self.friends_list_frame = ctk.CTkFrame(self.content_frame, fg_color=self.colors["DARK_PURPLE"], corner_radius=10)
        self.friends_list_frame.pack(fill="both", expand=True, padx=20, pady=10)
        
        ctk.CTkLabel(self.friends_list_frame, text="Your Friends",
                    font=("Arial", 16, "bold"), text_color=self.colors["WHITE"]).pack(anchor="w", padx=10, pady=5)
        
        self.update_friends_list_display()
    
    def send_friend_request(self):
        username = self.add_friend_entry.get().strip()
        if not username:
            messagebox.showerror("Error", "Please enter a username")
            return
        
        fr = friend_request(self.current_user)
        fr.sender_id = self.current_user.user_id
        fr.sender = self.current_user
        self.current_user.pending_requests.append(username)
        if fr.send_request():
            self.add_friend_entry.delete(0, "end")
            self.update_friend_requests_display()
    
    def update_friend_requests_display(self):
        # Clear current requests
        for widget in self.requests_frame.winfo_children()[1:]:
            widget.destroy()
        
        self.cursor.execute("SELECT request_id, sender_id FROM friend_requests WHERE receiver_id = %s AND status = 'pending'", 
                          (self.current_user.user_id,))
        requests = self.cursor.fetchall()
        
        for req in requests:
            request_id, sender_id = req
            self.cursor.execute("SELECT name FROM users WHERE user_id = %s", (sender_id,))
            sender_name = self.cursor.fetchone()[0]
            
            req_frame = ctk.CTkFrame(self.requests_frame, fg_color=self.colors["BLACK"], corner_radius=5)
            req_frame.pack(fill="x", padx=10, pady=5)
            
            ctk.CTkLabel(req_frame, text=f"Request from {sender_name}",
                        text_color=self.colors["WHITE"]).pack(side="left", padx=10)
            
            ctk.CTkButton(req_frame, text="Accept",
                         command=lambda rid=request_id, sname=sender_name: self.accept_friend_request(rid, sname),
                         fg_color=self.colors["PURPLE"], hover_color=self.colors["LIGHT_PURPLE"],
                         text_color=self.colors["WHITE"]).pack(side="right", padx=5)
            
            ctk.CTkButton(req_frame, text="Decline",
                         command=lambda rid=request_id: self.decline_friend_request(rid),
                         fg_color=self.colors["PURPLE"], hover_color=self.colors["LIGHT_PURPLE"],
                         text_color=self.colors["WHITE"]).pack(side="right", padx=5)
    
    def accept_friend_request(self, request_id, sender_name):
        fr = friend_request(self.current_user)
        fr.request_id = request_id
        fr.sender = user()
        fr.sender.name = sender_name
        fr.receiver = self.current_user.name
        fr.accept_request()
        self.friend_dropdown.configure(values=self.get_friend_names())
        self.update_friend_requests_display()
        self.update_friends_list_display()
        messagebox.showinfo("Success", f"{sender_name} added as friend")
    
    def decline_friend_request(self, request_id):
        fr = friend_request(self.current_user)
        fr.request_id = request_id
        fr.decline_request()
        self.update_friend_requests_display()
        messagebox.showinfo("Success", "Friend request declined")
    
    def update_friends_list_display(self):
        # Clear current friends list
        for widget in self.friends_list_frame.winfo_children()[1:]:
            widget.destroy()
        
        friend_names = self.get_friend_names()
        for friend in friend_names:
            friend_frame = ctk.CTkFrame(self.friends_list_frame, fg_color=self.colors["BLACK"], corner_radius=5)
            friend_frame.pack(fill="x", padx=10, pady=5)
            
            ctk.CTkLabel(friend_frame, text=friend,
                        text_color=self.colors["WHITE"]).pack(side="left", padx=10)
            
            ctk.CTkButton(friend_frame, text="Remove",
                         command=lambda f=friend: self.remove_friend(f),
                         fg_color=self.colors["PURPLE"], hover_color=self.colors["LIGHT_PURPLE"],
                         text_color=self.colors["WHITE"]).pack(side="right", padx=5)
    
    def get_friend_names(self):
        self.cursor.execute("SELECT friend_id FROM friends WHERE user_id = %s", (self.current_user.user_id,))
        friend_ids = [row[0] for row in self.cursor.fetchall()]
        friend_names = []
        for fid in friend_ids:
            self.cursor.execute("SELECT name FROM users WHERE user_id = %s", (fid,))
            friend_names.append(self.cursor.fetchone()[0])
        return friend_names
    
    def remove_friend(self, friend_name):
        self.current_user.remove_friend(friend_name)
        self.friend_dropdown.configure(values=self.get_friend_names() or ["No friends yet"])
        self.update_friends_list_display()
        messagebox.showinfo("Success", f"{friend_name} removed from friends")
    
    def show_profile(self):
        # Clear main content
        for widget in self.content_frame.winfo_children():
            widget.destroy()
        
        # Enable all sidebar buttons and disable Profile
        for btn in [self.info_btn, self.home_btn, self.messages_btn, self.friends_btn, self.settings_btn]:
            btn.configure(state="normal")
        self.profile_btn.configure(state="disabled")
        
        # Profile content
        self.profile_label = ctk.CTkLabel(self.content_frame, text="My Profile",
                                         font=("Arial", 24, "bold"), text_color=self.colors["WHITE"])
        self.profile_label.pack(pady=40)
        
        # Profile form
        self.profile_form = ctk.CTkFrame(self.content_frame, fg_color=self.colors["DARK_PURPLE"], corner_radius=10)
        self.profile_form.pack(fill="x", padx=50, pady=20)
        
        # Avatar placeholder
        self.avatar_frame = ctk.CTkFrame(self.profile_form, width=100, height=100, 
                                        fg_color=self.colors["BLACK"], corner_radius=50)
        self.avatar_frame.pack_propagate(False)
        self.avatar_frame.pack(pady=20)
        if self.current_user.profile_picture:
            try:
                img = Image.open(self.current_user.profile_picture)
                img.thumbnail((100, 100))
                photo = ctk.CTkImage(img)
                ctk.CTkLabel(self.avatar_frame, image=photo, text="").pack()
            except Exception:
                ctk.CTkLabel(self.avatar_frame, text="👤", font=("Arial", 40)).pack()
        else:
            ctk.CTkLabel(self.avatar_frame, text="👤", font=("Arial", 40)).pack()
        
        # Form fields
        fields = [
            ("Name", "name", True),
            ("Email", "email", True),
            ("Bio", "bio", True),
            ("Member Since", "member_since", False)
        ]
        
        self.profile_entries = {}
        
        for label, field, editable in fields:
            field_frame = ctk.CTkFrame(self.profile_form, fg_color="transparent")
            field_frame.pack(fill="x", padx=20, pady=5)
            
            ctk.CTkLabel(field_frame, text=label, width=120, anchor="w",
                        text_color=self.colors["WHITE"]).pack(side="left")
            
            if editable:
                if field == "bio":
                    entry = ctk.CTkTextbox(field_frame, height=60, width=200, fg_color=self.colors["BLACK"], 
                                          border_color=self.colors["PURPLE"], text_color=self.colors["WHITE"])
                    entry.pack(side="left", padx=10)
                    if getattr(self.current_user, field, ""):
                        entry.insert("1.0", getattr(self.current_user, field))
                else:
                    entry = ctk.CTkEntry(field_frame, width=200, fg_color=self.colors["BLACK"], 
                                        border_color=self.colors["PURPLE"], text_color=self.colors["WHITE"])
                    entry.pack(side="left", padx=10)
                    if getattr(self.current_user, field, ""):
                        entry.insert(0, getattr(self.current_user, field))
                self.profile_entries[field] = entry
            else:
                value = getattr(self.current_user, field, "") if hasattr(self.current_user, field) else ""
                ctk.CTkLabel(field_frame, text=value, anchor="w",
                            text_color=self.colors["LIGHT_PURPLE"]).pack(side="left", padx=10)
        
        # Profile picture update
        self.profile_picture_button = ctk.CTkButton(self.profile_form, text="Change Profile Picture",
                                                  command=lambda: self.select_profile_picture(),
                                                  fg_color=self.colors["PURPLE"], hover_color=self.colors["LIGHT_PURPLE"],
                                                  text_color=self.colors["WHITE"])
        self.profile_picture_button.pack(pady=10)
        
        # Save button
        self.save_btn = ctk.CTkButton(self.profile_form, text="Save Changes",
                                     command=self.save_profile,
                                     fg_color=self.colors["PURPLE"], hover_color=self.colors["LIGHT_PURPLE"],
                                     text_color=self.colors["WHITE"])
        self.save_btn.pack(pady=20)
    
    def save_profile(self):
        if not self.current_user:
            return
        
        new_name = self.profile_entries["name"].get().strip()
        new_email = self.profile_entries["email"].get().strip()
        new_bio = self.profile_entries["bio"].get("1.0", "end-1c").strip()
        
        if not all([new_name, new_email, new_bio]):
            messagebox.showerror("Error", "Please fill in all fields")
            return
        
        try:
            self.current_user.update_profile(new_name, self.profile_picture_path or self.current_user.profile_picture, new_bio)
            self.current_user.name = new_name
            self.current_user.email = new_email
            self.current_user.bio = new_bio
            if self.profile_picture_path:
                self.current_user.profile_picture = self.profile_picture_path
            self.profile_picture_path = None
            messagebox.showinfo("Success", "Profile updated successfully!")
            self.show_profile()
        except Error as e:
            messagebox.showerror("Error", f"Failed to update profile: {e}")
    
    def show_settings(self):
        # Clear main content
        for widget in self.content_frame.winfo_children():
            widget.destroy()
        
        # Enable all sidebar buttons and disable Settings
        for btn in [self.info_btn, self.home_btn, self.profile_btn, self.messages_btn, self.friends_btn]:
            btn.configure(state="normal")
        self.settings_btn.configure(state="disabled")
        
        # Settings content
        self.settings_label = ctk.CTkLabel(self.content_frame, text="Settings",
                                         font=("Arial", 24, "bold"), text_color=self.colors["WHITE"])
        self.settings_label.pack(pady=40)
        
        # Settings tabs
        self.settings_tabs = ctk.CTkTabview(self.content_frame, fg_color=self.colors["DARK_PURPLE"])
        self.settings_tabs.pack(fill="both", expand=True, padx=20, pady=10)
        
        # Add tabs
        self.settings_tabs.add("Security")
        self.settings_tabs.add("Notifications")
        self.settings_tabs.add("Appearance")
        
        # Security tab
        self.security_tab = self.settings_tabs.tab("Security")
        ctk.CTkLabel(self.security_tab, text="Security Settings", 
                    font=("Arial", 16), text_color=self.colors["WHITE"]).pack(pady=10, anchor="w")
        
        # Change password section
        ctk.CTkLabel(self.security_tab, text="Change Password", 
                    font=("Arial", 14), text_color=self.colors["WHITE"]).pack(pady=(20, 5), anchor="w")
        
        self.current_password_entry = ctk.CTkEntry(self.security_tab, placeholder_text="Current password", 
                                                 show="•", width=300, fg_color=self.colors["BLACK"], border_color=self.colors["PURPLE"],
                                                 text_color=self.colors["WHITE"])
        self.current_password_entry.pack(pady=5, anchor="w")
        
        self.new_password_entry = ctk.CTkEntry(self.security_tab, placeholder_text="New password", 
                                             show="•", width=300, fg_color=self.colors["BLACK"], border_color=self.colors["PURPLE"],
                                             text_color=self.colors["WHITE"])
        self.new_password_entry.pack(pady=5, anchor="w")
        
        self.confirm_new_password_entry = ctk.CTkEntry(self.security_tab, placeholder_text="Confirm new password", 
                                                     show="•", width=300, fg_color=self.colors["BLACK"], border_color=self.colors["PURPLE"],
                                                     text_color=self.colors["WHITE"])
        self.confirm_new_password_entry.pack(pady=5, anchor="w")
        
        self.change_password_btn = ctk.CTkButton(self.security_tab, text="Change Password",
                                               command=self.change_password,
                                               fg_color=self.colors["PURPLE"], hover_color=self.colors["LIGHT_PURPLE"],
                                               text_color=self.colors["WHITE"])
        self.change_password_btn.pack(pady=10, anchor="w")
        
        # Notifications tab
        self.notifications_tab = self.settings_tabs.tab("Notifications")
        ctk.CTkLabel(self.notifications_tab, text="Notification Settings", 
                    font=("Arial", 16), text_color=self.colors["WHITE"]).pack(pady=10, anchor="w")
        
        ctk.CTkCheckBox(self.notifications_tab, text="Notify on new posts",
                       variable=self.notify_posts_var, text_color=self.colors["WHITE"],
                       fg_color=self.colors["PURPLE"], hover_color=self.colors["LIGHT_PURPLE"]).pack(anchor="w", padx=20, pady=5)
        
        ctk.CTkCheckBox(self.notifications_tab, text="Notify on new messages",
                       variable=self.notify_messages_var, text_color=self.colors["WHITE"],
                       fg_color=self.colors["PURPLE"], hover_color=self.colors["LIGHT_PURPLE"]).pack(anchor="w", padx=20, pady=5)
        
        ctk.CTkCheckBox(self.notifications_tab, text="Notify on friend requests",
                       variable=self.notify_requests_var, text_color=self.colors["WHITE"],
                       fg_color=self.colors["PURPLE"], hover_color=self.colors["LIGHT_PURPLE"]).pack(anchor="w", padx=20, pady=5)
        
        # Appearance tab
        self.appearance_tab = self.settings_tabs.tab("Appearance")
        ctk.CTkLabel(self.appearance_tab, text="Appearance Settings", 
                    font=("Arial", 16), text_color=self.colors["WHITE"]).pack(pady=10, anchor="w")
        
        self.theme_label = ctk.CTkLabel(self.appearance_tab, text="Color Theme:",
                                      text_color=self.colors["WHITE"])
        self.theme_label.pack(pady=(20, 5), anchor="w")
        
        self.theme_var = ctk.StringVar(value=self.current_theme)
        themes = list(THEMES.keys())
        
        for theme in themes:
            ctk.CTkRadioButton(self.appearance_tab, text=theme,
                              variable=self.theme_var, value=theme,
                              command=self.change_theme,
                              text_color=self.colors["WHITE"], fg_color=self.colors["PURPLE"],
                              hover_color=self.colors["LIGHT_PURPLE"]).pack(anchor="w", padx=20, pady=2)
    
    def change_theme(self):
        self.current_theme = self.theme_var.get()
        self.update_theme()
    
    def change_password(self):
        current_password = self.current_password_entry.get()
        new_password = self.new_password_entry.get()
        confirm_password = self.confirm_new_password_entry.get()
        
        if not current_password or not new_password or not confirm_password:
            messagebox.showerror("Error", "Please fill in all password fields")
            return
        
        if new_password != confirm_password:
            messagebox.showerror("Error", "New passwords do not match")
            return
        
        self.cursor.execute("SELECT password_hash FROM users WHERE user_id = %s", (self.current_user.user_id,))
        stored_hash = self.cursor.fetchone()[0]
        if not bcrypt.checkpw(current_password.encode(), stored_hash.encode()):
            messagebox.showerror("Error", "Current password is incorrect")
            return
        
        self.current_user.change_password()
        self.current_user.password_hash = new_password
        messagebox.showinfo("Success", "Password changed successfully!")
        
        self.current_password_entry.delete(0, "end")
        self.new_password_entry.delete(0, "end")
        self.confirm_new_password_entry.delete(0, "end")

if __name__ == "__main__":
    app = SalfaApp()
    app.mainloop()