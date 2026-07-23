import sqlite3

DATABASE_NAME = "database/resume.db"


def create_database():

    conn = sqlite3.connect(DATABASE_NAME)
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS resumes (

            id INTEGER PRIMARY KEY AUTOINCREMENT,

            name TEXT,
            email TEXT,
            phone TEXT,

            github TEXT,
            linkedin TEXT,

            skills TEXT,

            ats_score REAL,

            predicted_role TEXT,
            confidence REAL,

            upload_time TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)

    conn.commit()
    conn.close()


def save_resume(
    name,
    email,
    phone,
    github,
    linkedin,
    skills,
    ats_score,
    predicted_role,
    confidence
):

    conn = sqlite3.connect(DATABASE_NAME)
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO resumes(

            name,
            email,
            phone,
            github,
            linkedin,
            skills,
            ats_score,
            predicted_role,
            confidence

        )

        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)

    """, (

        name,
        email,
        phone,
        github,
        linkedin,
        skills,
        ats_score,
        predicted_role,
        confidence

    ))

    conn.commit()
    conn.close()
def get_all_resumes():

    conn = sqlite3.connect(DATABASE_NAME)
    cursor = conn.cursor()

    cursor.execute("""
        SELECT
            id,
            name,
            email,
            phone,
            github,
            linkedin,
            skills,
            ats_score,
            predicted_role,
            confidence,
            upload_time
        FROM resumes
        ORDER BY upload_time DESC
    """)

    data = cursor.fetchall()

    conn.close()

    return data    