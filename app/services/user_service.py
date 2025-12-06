
import bcrypt
from pathlib import Path
from app.data.users import get_user_by_username, insert_user
from app.data.db import connect_database

def register_user(username, password, role="user"):
    if get_user_by_username(username):
        return False, f"User '{username}' already exists."

    password_hash = bcrypt.hashpw(
        password.encode(), bcrypt.gensalt()
    ).decode()

    insert_user(username, password_hash, role)
    return True, f"User '{username}' registered successfully."


def login_user(username, password):
    user = get_user_by_username(username)
    if not user:
        return False, "User not found."

    stored_hash = user[2]
    if bcrypt.checkpw(password.encode(), stored_hash.encode()):
        return True, "Login successful!"
    return False, "Incorrect password."


def migrate_users_from_file(filepath="DATA/users.txt"):
    filepath = Path(filepath)
    if not filepath.exists():
        print("⚠ No users.txt found — skipping migration.")
        return 0

    conn = connect_database()
    cursor = conn.cursor()
    migrated = 0

    with open(filepath, "r") as f:
        for line in f:
            line = line.strip()
            if not line:
                continue

            parts = line.split(",")
            if len(parts) >= 2:
                username, password_hash = parts[0], parts[1]

                cursor.execute("""
                    INSERT OR IGNORE INTO users (username, password_hash)
                    VALUES (?, ?)
                """, (username, password_hash))

                if cursor.rowcount > 0:
                    migrated += 1

    conn.commit()
    conn.close()
    print(f"Migrated {migrated} users")
    return migrated
