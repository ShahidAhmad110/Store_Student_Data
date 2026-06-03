import sqlite3

DB_NAME = "students.db"


def get_connection():
    return sqlite3.connect(DB_NAME)


def create_table():
    conn = get_connection()
    cur = conn.cursor()

    cur.execute("""
        CREATE TABLE IF NOT EXISTS student (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            first_name TEXT,
            last_name TEXT,
            cnic TEXT,
            dob TEXT,
            gender TEXT
        )
    """)

    conn.commit()
    conn.close()


def insert_student(first, last, cnic, dob, gender):
    conn = get_connection()
    cur = conn.cursor()

    cur.execute("""
        INSERT INTO student (first_name, last_name, cnic, dob, gender)
        VALUES (?, ?, ?, ?, ?)
    """, (first, last, cnic, dob, gender))

    conn.commit()
    student_id = cur.lastrowid
    conn.close()
    return student_id


def get_all_students():
    conn = get_connection()
    cur = conn.cursor()

    cur.execute("SELECT * FROM student")
    rows = cur.fetchall()
    conn.close()
    return rows


def search_students(keyword):
    conn = get_connection()
    cur = conn.cursor()

    like = f"%{keyword}%"
    cur.execute("""
        SELECT * FROM student
        WHERE first_name LIKE ? OR last_name LIKE ? OR cnic LIKE ?
    """, (like, like, like))

    rows = cur.fetchall()
    conn.close()
    return rows


def delete_student(student_id):
    conn = get_connection()
    cur = conn.cursor()

    cur.execute("DELETE FROM student WHERE id=?", (student_id,))
    conn.commit()
    conn.close()


def clear_all_students():
    conn = get_connection()
    cur = conn.cursor()

    cur.execute("DELETE FROM student")
    cur.execute("DELETE FROM sqlite_sequence WHERE name='student'")  # Reset ID

    conn.commit()
    conn.close()


create_table()
