python
# SQL Injection vulnerability
def get_user(user_id):
    query = f"SELECT * FROM users WHERE id = {user_id}"
    return query

# Hardcoded password
PASSWORD = "secret123"

# SQL Injection in login
def login(username, password):
    sql = f"SELECT * FROM users WHERE username='{username}'"
