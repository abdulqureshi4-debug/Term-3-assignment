import sqlite3 as sql
import re
from werkzeug.security import generate_password_hash, check_password_hash
import html
import os

DB_PATH = "database_files/database.db"

# Ensure database directory exists
os.makedirs("database_files", exist_ok=True)

def init_db():
    """Create tables if they don't exist"""
    con = sql.connect(DB_PATH)
    cur = con.cursor()
    
    # Users table
    cur.execute("""
        CREATE TABLE IF NOT EXISTS users (
            username TEXT PRIMARY KEY,
            password TEXT NOT NULL,
            dateOfBirth TEXT
        )
    """)
    
    # Feedback table with username column
    cur.execute("""
        CREATE TABLE IF NOT EXISTS feedback (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            feedback TEXT NOT NULL,
            username TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)
    
    con.commit()
    con.close()
    print("✅ Database initialized!")

def insertUser(username, password, DoB):
    # Input validation
    if not username or not password:
        return False
    
    # Remove dangerous characters
    username = re.sub(r'[^a-zA-Z0-9_]', '', username)
    
    if len(username) < 3:
        return False
    
    try:
        con = sql.connect(DB_PATH)
        cur = con.cursor()
        
        # Check if user exists - Parameterized query (SAFE)
        cur.execute("SELECT 1 FROM users WHERE username=?", (username,))
        if cur.fetchone():
            con.close()
            return False
        
        # Insert user with hashed password - Parameterized query (SAFE)
        cur.execute(
            "INSERT INTO users (username, password, dateOfBirth) VALUES (?, ?, ?)",
            (username, generate_password_hash(password), DoB)
        )
        con.commit()
        con.close()
        return True
    except Exception as e:
        print(f"Error inserting user: {e}")
        return False

def retrieveUsers(username, password):
    # Clean username
    username = re.sub(r'[^a-zA-Z0-9_]', '', username)
    
    if len(username) < 3:
        return False
    
    try:
        con = sql.connect(DB_PATH)
        cur = con.cursor()
        
        # Parameterized query - SAFE from SQL injection
        cur.execute("SELECT password FROM users WHERE username=?", (username,))
        row = cur.fetchone()
        con.close()
        
        if not row:
            return False
        
        # Verify password
        return check_password_hash(row[0], password)
    except Exception as e:
        print(f"Error retrieving user: {e}")
        return False

def insertFeedback(feedback, username=None):
    # Sanitize feedback - Escape HTML for XSS protection
    feedback = html.escape(feedback)
    feedback = feedback[:1000]  # Truncate
    
    if not feedback:
        return False
    
    try:
        con = sql.connect(DB_PATH)
        cur = con.cursor()
        # Parameterized query - SAFE
        cur.execute(
            "INSERT INTO feedback (feedback, username) VALUES (?, ?)",
            (feedback, username)
        )
        con.commit()
        con.close()
        print(f"✅ Feedback inserted for user: {username}")
        return True
    except Exception as e:
        print(f"Error inserting feedback: {e}")
        return False

def listFeedback():
    """Get all feedback with usernames"""
    try:
        con = sql.connect(DB_PATH)
        cur = con.cursor()
        # Get all feedback with usernames
        data = cur.execute(
            "SELECT id, feedback, username, created_at FROM feedback ORDER BY id DESC"
        ).fetchall()
        con.close()
        
        print(f"📋 Found {len(data)} feedback entries")  # Debug print
        
        # Return as list of tuples
        return data
    except Exception as e:
        print(f"Error listing feedback: {e}")
        return []

# Initialize database
init_db()