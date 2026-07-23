import sqlite3
import bcrypt
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DB_PATH = os.path.join(BASE_DIR, "resume.db")


def create_admin():
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    username = "admin"
    password = "admin123"

    hashed_password = bcrypt.hashpw(
        password.encode(),
        bcrypt.gensalt()
    )

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS admins(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        username TEXT UNIQUE,
        password BLOB
    )
    """)

    cursor.execute(
        "SELECT * FROM admins WHERE username=?",
        (username,)
    )

    if cursor.fetchone() is None:

        cursor.execute(
            "INSERT INTO admins(username,password) VALUES(?,?)",
            (username, hashed_password)
        )

        print("Admin Created Successfully")

    else:

        print("Admin Already Exists")

    conn.commit()
    conn.close()


if __name__ == "__main__":
    create_admin()