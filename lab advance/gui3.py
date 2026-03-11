import customtkinter as ctk
from tkinter import messagebox
import webbrowser
from datetime import datetime
import uuid
from PIL import Image, ImageTk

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
        
        # User data (for demo purposes)
        self.current_user = None
        self.posts = []
        self.messages = {}
        self.friends = []
        self.friend_requests = []
        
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
        
        # Load and display image
        try:
            self.left_image = Image.open("left_image.png")  # Replace with your image path
            self.left_image = self.left_image.resize((300, 700), Image.Resampling.LANCZOS)
            self.left_photo = ImageTk.PhotoImage(self.left_image)
            self.image_label = ctk.CTkLabel(self.left_frame, image=self.left_photo, text="")
            self.image_label.pack(pady=(0, 50))
        except Exception as e:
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
        
        # Username entry
        self.new_username_label = ctk.CTkLabel(self.right_frame, text="Username", 
                                             font=("Arial", 12), anchor="w", text_color=self.colors["WHITE"])
        self.new_username_label.pack(fill="x", padx=40, pady=(0, 5))
        self.new_username_entry = ctk.CTkEntry(self.right_frame, placeholder_text="Choose a username", 
                                             width=220, fg_color=self.colors["BLACK"], border_color=self.colors["PURPLE"],
                                             text_color=self.colors["WHITE"])
        self.new_username_entry.pack(pady=(0, 15))
        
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
        
        # Load and display image
        try:
            self.left_image = Image.open("left_image.png")  # Replace with your image path
            self.left_image = self.left_image.resize((300, 700), Image.Resampling.LANCZOS)
            self.left_photo = ImageTk.PhotoImage(self.left_image)
            self.image_label = ctk.CTkLabel(self.left_frame, image=self.left_photo, text="")
            self.image_label.pack(pady=(0, 50))
        except Exception as e:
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
        
        # Username entry
        self.username_label = ctk.CTkLabel(self.right_frame, text="Username or Email", 
                                         font=("Arial", 12), anchor="w", text_color=self.colors["WHITE"])
        self.username_label.pack(fill="x", padx=40, pady=(0, 5))
        self.username_entry = ctk.CTkEntry(self.right_frame, placeholder_text="Enter your username or email", 
                                         width=220, fg_color=self.colors["BLACK"], border_color=self.colors["PURPLE"],
                                         text_color=self.colors["WHITE"])
        self.username_entry.pack(pady=(0, 20))
        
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
        username = self.new_username_entry.get()
        email = self.email_entry.get()
        password = self.new_password_entry.get()
        confirm_password = self.confirm_password_entry.get()
        
        if not username or not email or not password or not confirm_password:
            messagebox.showerror("Error", "Please fill in all fields")
            return
        
        if password != confirm_password:
            messagebox.showerror("Error", "Passwords do not match")
            return
        
        if not self.terms_check.get():
            messagebox.showerror("Error", "You must agree to the terms and conditions")
            return
        
        # Store user data
        self.current_user = {
            "username": username,
            "email": email,
            "password": password,
            "first_name": "",
            "last_name": "",
            "member_since": "Today"
        }
        
        messagebox.showinfo("Success", "Account created successfully!")
        self.show_information()
    
    def login(self):
        username_or_email = self.username_entry.get()
        password = self.password_entry.get()
        
        if not username_or_email or not password:
            messagebox.showerror("Error", "Please enter both username/email and password")
            return
        
        if self.current_user:
            if (username_or_email == self.current_user["username"] or 
                username_or_email == self.current_user["email"]) and \
                password == self.current_user["password"]:
                messagebox.showinfo("Success", f"Welcome back, {self.current_user['username']}!")
                self.show_information()
                return
        
        messagebox.showerror("Error", "Invalid username/email or password")
    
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
        
        # Information content (previously Dashboard)
        self.info_label = ctk.CTkLabel(self.content_frame, text="Information",
                                      font=("Arial", 24, "bold"), text_color=self.colors["WHITE"])
        self.info_label.pack(pady=40)
        
        # Welcome message
        if self.current_user:
            welcome_msg = f"Welcome, {self.current_user['username']}! This is the Information page."
            self.welcome_label = ctk.CTkLabel(self.content_frame, text=welcome_msg,
                                            font=("Arial", 16), text_color=self.colors["LIGHT_PURPLE"])
            self.welcome_label.pack(pady=(0, 40))
        
        # Stats cards
        self.stats_frame = ctk.CTkFrame(self.content_frame, fg_color="transparent")
        self.stats_frame.pack(fill="x", padx=20, pady=10)
        
        self.stat_card1 = ctk.CTkFrame(self.stats_frame, width=200, height=100, 
                                      fg_color=self.colors["DARK_PURPLE"], corner_radius=10)
        self.stat_card1.pack_propagate(False)
        self.stat_card1.pack(side="left", padx=10, pady=10)
        ctk.CTkLabel(self.stat_card1, text="Your Projects", 
                    font=("Arial", 14), text_color=self.colors["WHITE"]).pack(pady=(15, 5))
        ctk.CTkLabel(self.stat_card1, text="5", 
                    font=("Arial", 24, "bold"), text_color=self.colors["LIGHT_PURPLE"]).pack()
        
        self.stat_card2 = ctk.CTkFrame(self.stats_frame, width=200, height=100, 
                                      fg_color=self.colors["DARK_PURPLE"], corner_radius=10)
        self.stat_card2.pack_propagate(False)
        self.stat_card2.pack(side="left", padx=10, pady=10)
        ctk.CTkLabel(self.stat_card2, text="Tasks Due", 
                    font=("Arial", 14), text_color=self.colors["WHITE"]).pack(pady=(15, 5))
        ctk.CTkLabel(self.stat_card2, text="3", 
                    font=("Arial", 24, "bold"), text_color=self.colors["LIGHT_PURPLE"]).pack()
        
        self.stat_card3 = ctk.CTkFrame(self.stats_frame, width=200, height=100, 
                                      fg_color=self.colors["DARK_PURPLE"], corner_radius=10)
        self.stat_card3.pack_propagate(False)
        self.stat_card3.pack(side="left", padx=10, pady=10)
        ctk.CTkLabel(self.stat_card3, text="Notifications", 
                    font=("Arial", 14), text_color=self.colors["WHITE"]).pack(pady=(15, 5))
        ctk.CTkLabel(self.stat_card3, text="2", 
                    font=("Arial", 24, "bold"), text_color=self.colors["LIGHT_PURPLE"]).pack()
        
        # Recent activity
        self.activity_frame = ctk.CTkFrame(self.content_frame, fg_color=self.colors["DARK_PURPLE"], corner_radius=10)
        self.activity_frame.pack(fill="both", expand=True, padx=20, pady=20)
        
        ctk.CTkLabel(self.activity_frame, text="Recent Activity", 
                    font=("Arial", 16, "bold"), text_color=self.colors["WHITE"]).pack(pady=10, anchor="w", padx=10)
        
        # Activity list
        activities = [
            "Created new project 'Website Redesign'",
            "Completed task 'Update homepage'",
            "Received message from team member",
            "Updated profile information",
            "System maintenance scheduled"
        ]
        
        for activity in activities:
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
        
        self.post_button = ctk.CTkButton(self.post_frame, text="Post",
                                       command=self.create_post,
                                       fg_color=self.colors["PURPLE"], hover_color=self.colors["LIGHT_PURPLE"],
                                       text_color=self.colors["WHITE"])
        self.post_button.pack(pady=10)
        
        # Posts display
        self.posts_container = ctk.CTkScrollableFrame(self.content_frame, fg_color=self.colors["DARK_PURPLE"])
        self.posts_container.pack(fill="both", expand=True, padx=20, pady=10)
        
        self.update_posts_display()
    
    def create_post(self):
        content = self.post_entry.get("1.0", "end-1c").strip()
        if not content:
            messagebox.showerror("Error", "Post cannot be empty")
            return
        
        self.posts.append({
            "id": str(uuid.uuid4()),
            "username": self.current_user["username"],
            "content": content,
            "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        })
        
        self.post_entry.delete("1.0", "end")
        self.update_posts_display()
    
    def update_posts_display(self):
        # Clear current posts
        for widget in self.posts_container.winfo_children():
            widget.destroy()
        
        # Display posts
        for post in reversed(self.posts):
            post_frame = ctk.CTkFrame(self.posts_container, fg_color=self.colors["BLACK"], corner_radius=5)
            post_frame.pack(fill="x", padx=10, pady=5)
            
            ctk.CTkLabel(post_frame, text=f"{post['username']} • {post['timestamp']}",
                        font=("Arial", 12), text_color=self.colors["LIGHT_PURPLE"]).pack(anchor="w", padx=10, pady=5)
            ctk.CTkLabel(post_frame, text=post['content'],
                        font=("Arial", 14), text_color=self.colors["WHITE"], wraplength=800).pack(anchor="w", padx=10, pady=5)
    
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
                                         font=("Arial", 28, "bold"), text_color=self.colors["WHITE"])
        self.messages_label.pack(pady=(30, 20))
        
        # Load and set background image
        try:
            self.bg_image = Image.open("messages_background.png")  # Replace with your image path
            self.bg_image = self.bg_image.resize((self.content_frame.winfo_screenwidth(), self.content_frame.winfo_screenheight()), Image.Resampling.LANCZOS)
            self.bg_photo = ImageTk.PhotoImage(self.bg_image)
            self.bg_label = ctk.CTkLabel(self.content_frame, image=self.bg_photo)
            self.bg_label.place(x=0, y=0, relwidth=1, relheight=1)
            self.bg_label.lower()  # Ensure background stays behind other widgets
        except Exception as e:
            pass
        
        # Friend selection
        self.friend_select_frame = ctk.CTkFrame(self.content_frame, fg_color=self.colors["DARK_PURPLE"], corner_radius=10, border_width=1, border_color=self.colors["PURPLE"])
        self.friend_select_frame.pack(fill="x", padx=40, pady=10)
        
        self.friend_var = ctk.StringVar()
        self.friend_dropdown = ctk.CTkOptionMenu(self.friend_select_frame, variable=self.friend_var,
                                               values=self.friends or ["No friends yet"],
                                               fg_color=self.colors["PURPLE"], button_color=self.colors["LIGHT_PURPLE"],
                                               text_color=self.colors["WHITE"], font=("Arial", 14), width=200, height=40)
        self.friend_dropdown.pack(side="left", padx=15, pady=10)
        
        self.refresh_button = ctk.CTkButton(self.friend_select_frame, text="Refresh",
                                         command=self.update_messages_display,
                                         fg_color=self.colors["PURPLE"], hover_color=self.colors["LIGHT_PURPLE"],
                                         text_color=self.colors["WHITE"], font=("Arial", 14), width=120, height=40, corner_radius=10)
        self.refresh_button.pack(side="left", padx=15, pady=10)
        
        # Message display
        self.messages_container = ctk.CTkScrollableFrame(self.content_frame, fg_color="transparent")
        self.messages_container.pack(fill="both", expand=True, padx=40, pady=20)
        
        # Message input
        self.message_input_frame = ctk.CTkFrame(self.content_frame, fg_color=self.colors["DARK_PURPLE"], corner_radius=10, border_width=1, border_color=self.colors["PURPLE"])
        self.message_input_frame.pack(fill="x", padx=40, pady=(0, 20))
        
        self.message_entry = ctk.CTkEntry(self.message_input_frame, placeholder_text="Type a message...",
                                        fg_color=self.colors["BLACK"], border_color=self.colors["PURPLE"],
                                        text_color=self.colors["WHITE"], font=("Arial", 14), width=600, height=40, corner_radius=10)
        self.message_entry.pack(side="left", padx=15, pady=10, fill="x", expand=True)
        
        self.send_button = ctk.CTkButton(self.message_input_frame, text="Send",
                                       command=self.send_message,
                                       fg_color=self.colors["LIGHT_PURPLE"], hover_color=self.colors["PURPLE"],
                                       text_color=self.colors["WHITE"], font=("Arial", 14, "bold"), width=120, height=40, corner_radius=10)
        self.send_button.pack(side="right", padx=15, pady=10)
        
        self.update_messages_display()
    
    def send_message(self):
        recipient = self.friend_var.get()
        if recipient == "No friends yet":
            messagebox.showerror("Error", "Please select a valid friend to message")
            return
        
        content = self.message_entry.get().strip()
        if not content:
            messagebox.showerror("Error", "Message cannot be empty")
            return
        
        conversation_id = tuple(sorted([self.current_user["username"], recipient]))
        if conversation_id not in self.messages:
            self.messages[conversation_id] = []
            
        self.messages[conversation_id].append({
            "sender": self.current_user["username"],
            "content": content,
            "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        })
        
        self.message_entry.delete(0, "end")
        self.update_messages_display()
    
    def update_messages_display(self):
        # Clear current messages
        for widget in self.messages_container.winfo_children():
            widget.destroy()
        
        recipient = self.friend_var.get()
        if recipient == "No friends yet":
            return
            
        conversation_id = tuple(sorted([self.current_user["username"], recipient]))
        if conversation_id in self.messages:
            for msg in self.messages[conversation_id]:
                align = "e" if msg["sender"] == self.current_user["username"] else "w"
                fg_color = self.colors["PURPLE"] if msg["sender"] == self.current_user["username"] else self.colors["GRAY"]
                
                msg_frame = ctk.CTkFrame(self.messages_container, fg_color=fg_color, corner_radius=15, border_width=1, border_color=self.colors["LIGHT_PURPLE"])
                msg_frame.pack(fill="x", padx=100, pady=10, anchor=align)
                
                ctk.CTkLabel(msg_frame, text=f"{msg['sender']} • {msg['timestamp']}",
                            font=("Arial", 10), text_color=self.colors["LIGHT_PURPLE"]).pack(anchor=align, padx=15, pady=(10, 5))
                ctk.CTkLabel(msg_frame, text=msg['content'],
                            font=("Arial", 14), text_color=self.colors["WHITE"], wraplength=600).pack(anchor=align, padx=15, pady=(0, 10))
    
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
        
        if username == self.current_user["username"]:
            messagebox.showerror("Error", "You cannot send a friend request to yourself")
            return
            
        if username in self.friends:
            messagebox.showerror("Error", "User is already your friend")
            return
            
        if username in [req["username"] for req in self.friend_requests]:
            messagebox.showerror("Error", "Friend request already sent")
            return
            
        self.friend_requests.append({
            "username": username,
            "status": "pending"
        })
        self.add_friend_entry.delete(0, "end")
        self.update_friend_requests_display()
        messagebox.showinfo("Success", f"Friend request sent to {username}")
    
    def update_friend_requests_display(self):
        # Clear current requests
        for widget in self.requests_frame.winfo_children()[1:]:  # Skip title
            widget.destroy()
        
        for req in self.friend_requests:
            if req["status"] == "pending":
                req_frame = ctk.CTkFrame(self.requests_frame, fg_color=self.colors["BLACK"], corner_radius=5)
                req_frame.pack(fill="x", padx=10, pady=5)
                
                ctk.CTkLabel(req_frame, text=f"Request from/to {req['username']}",
                            text_color=self.colors["WHITE"]).pack(side="left", padx=10)
                
                ctk.CTkButton(req_frame, text="Accept",
                            command=lambda u=req['username']: self.accept_friend_request(u),
                            fg_color=self.colors["PURPLE"], hover_color=self.colors["LIGHT_PURPLE"],
                            text_color=self.colors["WHITE"]).pack(side="right", padx=5)
                
                ctk.CTkButton(req_frame, text="Decline",
                            command=lambda u=req['username']: self.decline_friend_request(u),
                            fg_color=self.colors["PURPLE"], hover_color=self.colors["LIGHT_PURPLE"],
                            text_color=self.colors["WHITE"]).pack(side="right", padx=5)
    
    def accept_friend_request(self, username):
        self.friends.append(username)
        self.friend_requests = [req for req in self.friend_requests if req["username"] != username]
        self.friend_dropdown.configure(values=self.friends or ["No friends yet"])
        self.update_friend_requests_display()
        self.update_friends_list_display()
        messagebox.showinfo("Success", f"{username} added as friend")
    
    def decline_friend_request(self, username):
        self.friend_requests = [req for req in self.friend_requests if req["username"] != username]
        self.update_friend_requests_display()
        messagebox.showinfo("Success", f"Friend request from {username} declined")
    
    def update_friends_list_display(self):
        # Clear current friends list
        for widget in self.friends_list_frame.winfo_children()[1:]:  # Skip title
            widget.destroy()
        
        for friend in self.friends:
            friend_frame = ctk.CTkFrame(self.friends_list_frame, fg_color=self.colors["BLACK"], corner_radius=5)
            friend_frame.pack(fill="x", padx=10, pady=5)
            
            ctk.CTkLabel(friend_frame, text=friend,
                        text_color=self.colors["WHITE"]).pack(side="left", padx=10)
            
            ctk.CTkButton(friend_frame, text="Remove",
                         command=lambda f=friend: self.remove_friend(f),
                         fg_color=self.colors["PURPLE"], hover_color=self.colors["LIGHT_PURPLE"],
                         text_color=self.colors["WHITE"]).pack(side="right", padx=5)
    
    def remove_friend(self, friend):
        self.friends.remove(friend)
        self.friend_dropdown.configure(values=self.friends or ["No friends yet"])
        self.update_friends_list_display()
        messagebox.showinfo("Success", f"{friend} removed from friends")
    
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
        ctk.CTkLabel(self.avatar_frame, text="👤", font=("Arial", 40)).pack()
        
        # Form fields
        fields = [
            ("Username", "username", False),
            ("Email", "email", True),
            ("First Name", "first_name", True),
            ("Last Name", "last_name", True),
            ("Member Since", "member_since", False)
        ]
        
        self.profile_entries = {}
        
        for label, field, editable in fields:
            field_frame = ctk.CTkFrame(self.profile_form, fg_color="transparent")
            field_frame.pack(fill="x", padx=20, pady=5)
            
            ctk.CTkLabel(field_frame, text=label, width=120, anchor="w",
                        text_color=self.colors["WHITE"]).pack(side="left")
            
            if editable:
                entry = ctk.CTkEntry(field_frame, width=200, fg_color=self.colors["BLACK"], 
                                    border_color=self.colors["PURPLE"], text_color=self.colors["WHITE"])
                entry.pack(side="left", padx=10)
                
                if self.current_user and field in self.current_user:
                    entry.insert(0, self.current_user[field])
                
                self.profile_entries[field] = entry
            else:
                value = self.current_user[field] if (self.current_user and field in self.current_user) else ""
                ctk.CTkLabel(field_frame, text=value, anchor="w",
                            text_color=self.colors["LIGHT_PURPLE"]).pack(side="left", padx=10)
        
        # Save button
        self.save_btn = ctk.CTkButton(self.profile_form, text="Save Changes",
                                     command=self.save_profile,
                                     fg_color=self.colors["PURPLE"], hover_color=self.colors["LIGHT_PURPLE"],
                                     text_color=self.colors["WHITE"])
        self.save_btn.pack(pady=20)
    
    def save_profile(self):
        if not self.current_user:
            return
        
        for field, entry in self.profile_entries.items():
            self.current_user[field] = entry.get()
        
        messagebox.showinfo("Success", "Profile updated successfully!")
        self.show_profile()
    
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
        
        # Add tabs (removed Account tab)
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
        
        self.notify_posts_var = ctk.BooleanVar(value=True)
        ctk.CTkCheckBox(self.notifications_tab, text="Notify on new posts",
                       variable=self.notify_posts_var, text_color=self.colors["WHITE"],
                       fg_color=self.colors["PURPLE"], hover_color=self.colors["LIGHT_PURPLE"]).pack(anchor="w", padx=20, pady=5)
        
        self.notify_messages_var = ctk.BooleanVar(value=True)
        ctk.CTkCheckBox(self.notifications_tab, text="Notify on new messages",
                       variable=self.notify_messages_var, text_color=self.colors["WHITE"],
                       fg_color=self.colors["PURPLE"], hover_color=self.colors["LIGHT_PURPLE"]).pack(anchor="w", padx=20, pady=5)
        
        self.notify_requests_var = ctk.BooleanVar(value=True)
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
        
        if not self.current_user or current_password != self.current_user["password"]:
            messagebox.showerror("Error", "Current password is incorrect")
            return
        
        self.current_user["password"] = new_password
        messagebox.showinfo("Success", "Password changed successfully!")
        
        self.current_password_entry.delete(0, "end")
        self.new_password_entry.delete(0, "end")
        self.confirm_new_password_entry.delete(0, "end")

if __name__ == "__main__":
    app = SalfaApp()
    app.mainloop()