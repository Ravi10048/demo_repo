"""Simple user management API with intentional issues for testing AI code review."""
import sqlite3
import os

# Hardcoded secret key - SECURITY ISSUE
SECRET_KEY = "super-secret-key-12345"
DATABASE = "users.db"

def get_user(email):
    """Get user by email - SQL INJECTION vulnerability."""
    conn = sqlite3.connect(DATABASE)
    cursor = conn.cursor()
    # Vulnerable to SQL injection
    query = f"SELECT * FROM users WHERE email = '{email}'"
    cursor.execute(query)
    result = cursor.fetchone()
    conn.close()
    return result

def delete_file(filename):
    """Delete a file - PATH TRAVERSAL vulnerability."""
    # No validation - attacker can pass ../../etc/passwd
    filepath = f"/uploads/{filename}"
    os.remove(filepath)
    return True

def process_items(items):
    """Process items - PERFORMANCE issue."""
    results = []
    for item in items:
        # N+1 query problem
        conn = sqlite3.connect(DATABASE)
        cursor = conn.cursor()
        cursor.execute(f"SELECT * FROM inventory WHERE id = {item['id']}")
        data = cursor.fetchone()
        conn.close()
        results.append(data)
    return results

def login(username, password):
    """Login function - multiple issues."""
    conn = sqlite3.connect(DATABASE)
    cursor = conn.cursor()
    # SQL injection + password stored in plain text
    cursor.execute(f"SELECT * FROM users WHERE username = '{username}' AND password = '{password}'")
    user = cursor.fetchone()
    if user:
        return {"token": SECRET_KEY + str(user[0])}
    # Silent failure - no error handling
    return None

def read_config():
    """Read config - no error handling."""
    with open("config.json") as f:
        import json
        data = json.load(f)
    return data

def calculate_average(numbers):
    """Calculate average - potential division by zero."""
    total = sum(numbers)
    return total / len(numbers)
