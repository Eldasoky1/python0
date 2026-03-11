from mysql.connector import connect, Error
from uuid import uuid4
from datetime import datetime
import bcrypt  # For password hashing
from getpass import getpass 
# Database Configuration
DB_CONFIG = {
    'host': 'localhost',
    'user': 'root',
    'password': 'FbClone@1234',
    'database': 'facebook_clone'
}

class DatabaseConnection:
    _instance = None
    
    def __new__(cls):
        if not cls._instance:
            cls._instance = super().__new__(cls)
            try:
                cls.connection = connect(**DB_CONFIG)
                cls.cursor = cls.connection.cursor(dictionary=True)
            except Error as e:
                print(f"Database connection failed: {e}")
        return cls._instance

# Base Model Class
class BaseModel:
    def __init__(self):
        db = DatabaseConnection()
        self.conn = db.connection
        self.cursor = db.cursor

# User Class Implementation
class User(BaseModel):
    def __init__(self):
        super().__init__()
        self.user_id = ""
        self.name = ""
        self.email = ""
        self.password_hash = ""
        self.profile_picture = None
        self.bio = ""
    def create_profile(self, name, email, password, profile_picture, bio):
        user_id = str(uuid4())
        hashed_pw = bcrypt.hashpw(password.encode(), bcrypt.gensalt())
        
        query = """
        INSERT INTO users (user_id, name, email, password_hash, profile_picture, bio)
        VALUES (%s, %s, %s, %s, %s, %s)
        """
        try:
            self.cursor.execute(query, (user_id, name, email, hashed_pw, profile_picture, bio))
            self.conn.commit()
            return user_id
        except Error as e:
            print(f"Error creating user: {e}")
            return None
    def email_exists(self, email):
        """Check if email is already registered"""
        try:
            query = "SELECT COUNT(*) AS count FROM users WHERE email = %s"
            self.cursor.execute(query, (email,))
            result = self.cursor.fetchone()
            return result['count'] > 0
        except Error as e:
            print(f"Email check error: {e}")
            return False
    def get_user(self, user_id):
        query = "SELECT * FROM users WHERE user_id = %s"
        self.cursor.execute(query, (user_id,))
        return self.cursor.fetchone()

    def update_profile(self, user_id, **kwargs):
        set_clause = ", ".join([f"{k} = %s" for k in kwargs])
        values = list(kwargs.values()) + [user_id]
        
        query = f"UPDATE users SET {set_clause} WHERE user_id = %s"
        try:
            self.cursor.execute(query, values)
            self.conn.commit()
            return True
        except Error as e:
            print(f"Error updating profile: {e}")
            return False

# Post Class Implementation
class Post(BaseModel):
    def create_post(self, user_id, content):
        post_id = str(uuid4())
        query = """
        INSERT INTO posts (post_id, user_id, content)
        VALUES (%s, %s, %s)
        """
        try:
            self.cursor.execute(query, (post_id, user_id, content))
            self.conn.commit()
            return post_id
        except Error as e:
            print(f"Error creating post: {e}")
            return None

    def like_post(self, post_id, user_id):
        query = """
        INSERT INTO post_likes (post_id, user_id)
        VALUES (%s, %s)
        """
        try:
            self.cursor.execute(query, (post_id, user_id))
            self.conn.commit()
            return True
        except Error as e:
            print(f"Error liking post: {e}")
            return False

# Friend Request Implementation
class FriendRequest(BaseModel):
    def send_request(self, sender_id, receiver_id):
        request_id = str(uuid4())
        query = """
        INSERT INTO friend_requests (request_id, sender_id, receiver_id)
        VALUES (%s, %s, %s)
        """
        try:
            self.cursor.execute(query, (request_id, sender_id, receiver_id))
            self.conn.commit()
            return request_id
        except Error as e:
            print(f"Error sending friend request: {e}")
            return None

    def accept_request(self, request_id):
        # Update request status
        update_query = """
        UPDATE friend_requests 
        SET status = 'accepted' 
        WHERE request_id = %s
        """
        
        # Create mutual friendship
        friend_query = """
        INSERT INTO friends (user_id, friend_id)
        SELECT sender_id, receiver_id FROM friend_requests
        WHERE request_id = %s
        UNION
        SELECT receiver_id, sender_id FROM friend_requests
        WHERE request_id = %s
        """
        try:
            self.cursor.execute(update_query, (request_id,))
            self.cursor.execute(friend_query, (request_id, request_id))
            self.conn.commit()
            return True
        except Error as e:
            self.conn.rollback()
            print(f"Error accepting request: {e}")
            return False

# Message Class Implementation
class Message(BaseModel):
    def send_message(self, sender_id, receiver_id, content):
        message_id = str(uuid4())
        query = """
        INSERT INTO messages (message_id, sender_id, receiver_id, content)
        VALUES (%s, %s, %s, %s)
        """
        try:
            self.cursor.execute(query, (message_id, sender_id, receiver_id, content))
            self.conn.commit()
            return message_id
        except Error as e:
            print(f"Error sending message: {e}")
            return None

# Admin Class Implementation
class Admin(BaseModel):
    def ban_user(self, user_id):
        query = "UPDATE users SET is_banned = TRUE WHERE user_id = %s"
        try:
            self.cursor.execute(query, (user_id,))
            self.conn.commit()
            return True
        except Error as e:
            print(f"Error banning user: {e}")
            return False

    def delete_post(self, post_id):
        query = "DELETE FROM posts WHERE post_id = %s"
        try:
            self.cursor.execute(query, (post_id,))
            self.conn.commit()
            return True
        except Error as e:
            print(f"Error deleting post: {e}")
            return False

# Page Class Implementation
class Page(BaseModel):
    def create_page(self, name, owner_id):
        page_id = str(uuid4())
        query = """
        INSERT INTO pages (page_id, name, owner_id)
        VALUES (%s, %s, %s)
        """
        try:
            self.cursor.execute(query, (page_id, name, owner_id))
            self.conn.commit()
            return page_id
        except Error as e:
            print(f"Error creating page: {e}")
            return None

    def follow_page(self, page_id, user_id):
        query = """
        INSERT INTO page_followers (page_id, user_id)
        VALUES (%s, %s)
        """
        try:
            self.cursor.execute(query, (page_id, user_id))
            self.conn.commit()
            return True
        except Error as e:
            print(f"Error following page: {e}")
            return False



def main():
    try:
        # Initialize database connection
        db = DatabaseConnection()
        user_db = User()
        post_db = Post()

        # User Registration
        print("\n=== Create Your Profile ===")
        name = input("Enter your name: ").strip()
        email = input("Enter email: ").strip().lower()
        
        # Check if email exists
        while user_db.email_exists(email):
            print("❌ Email already registered! Try another.")
            email = input("Enter new email: ").strip().lower()
            
        password = getpass("Enter password: ").strip()
        profile_pic = input("Profile picture URL (optional): ").strip() or None
        bio = input("Bio (optional): ").strip() or None

        # Create User
        user_id = user_db.create_profile(
            name=name,
            email=email,
            password=password,
            profile_picture=profile_pic,
            bio=bio
        )
        if not user_id:
            raise RuntimeError("Failed to create user profile")
        print("✅ Profile created successfully!")

        # Create First Post
        print("\n=== Create Your First Post ===")
        post_content = input("What's on your mind? ").strip()
        post_id = post_db.create_post(user_id, post_content)
        if not post_id:
            raise RuntimeError("Failed to create post")
        print("✅ Post published!")

        # Like the Post
        if input("\nLike your own post? (y/n): ").lower() == 'y':
            if post_db.like_post(post_id, user_id):
                print("✅ Post liked!")
            else:
                print("❌ Failed to like post")

        # View Profile
        if input("\nView your profile? (y/n): ").lower() == 'y':
            profile = user_db.get_user(user_id)
            print("\n=== Your Profile ===")
            print(f"Name: {profile['name']}")
            print(f"Email: {profile['email']}")
            print(f"Bio: {profile['bio'] or 'No bio yet'}")

    except Error as e:
        print(f"Database error: {str(e)}")
    except Exception as e:
        print(f"Error: {str(e)}")
    finally:
        if 'db' in locals():
            db.cursor.close()
            db.connection.close()

if __name__ == "__main__":
    main()