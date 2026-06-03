import psycopg2
#
# def insert_student(first_name, last_name, cnic, dob, gender):
#     try:
#         # -----------------------------
#         # Connect to PostgreSQL
#         # -----------------------------
#         conn = psycopg2.connect(
#             host="localhost",
#             database="student_db",
#             user="postgres",
#             password="Shahid$4321"
#         )
#         cursor = conn.cursor()
#
#         # -----------------------------
#         # Insert Query (no ID included)
#         # -----------------------------
#         query = """
#         INSERT INTO public.student (id,first_name, last_name, cnic, dob, gender)
#         VALUES (%s, %s, %s, %s, %s)
#         """
#
#         # Execute
#         cursor.execute(query, (first_name, last_name, cnic, dob, gender))
#         conn.commit()
#
#
#         print("Student inserted successfully!")
#
#     except Exception as e:
#
#         print("Error:", e)
#
#     finally:
#         if cursor:
#             cursor.close()
#         if conn:
#             conn.close()
#
#
# def get_all_students():
#     conn = None
#     cursor = None
#     try:
#         # Connect to PostgreSQL
#         conn = psycopg2.connect(
#             host="localhost",
#             database="student_db",
#             user="postgres",
#             password="Shahid$4321"
#         )
#
#         cursor = conn.cursor()
#         cursor.execute("SELECT * FROM public.student;")
#         rows = cursor.fetchall()
#         print(rows)
#         return rows
#
#     except Exception as e:
#         print("Error:", e)
#
#     finally:
#         if cursor is not None:
#             cursor.close()
#         if conn is not None:
#             conn.close()
#
#
# def delete_student(student_id):
#     conn = None
#     cur = None
#     try:
#         conn = psycopg2.connect(
#             host="localhost",
#             database="student_db",
#             user="postgres",
#             password="Shahid$4321"
#         )
#         cur = conn.cursor()
#         cur.execute("DELETE FROM student where id = %s", (int(student_id),))
#
#         conn.commit()
#         print("Deleted student with id " + student_id)
#     except Exception as e:
#         print("Delete Error:", e)
#     finally:
#         if cur:
#             cur.close()
#         if conn:
#             conn.close()
#
# import sqlite3
#
# DB_NAME = "students.db"
#
#
# def get_connection():
#     return sqlite3.connect(DB_NAME)
#
#
# def create_table():
#     conn = get_connection()
#     cur = conn.cursor()
#
#     cur.execute("""
#         CREATE TABLE IF NOT EXISTS student (
#             id INTEGER PRIMARY KEY AUTOINCREMENT,
#             first_name TEXT,
#             last_name TEXT,
#             cnic TEXT,
#             dob TEXT,
#             gender TEXT
#         )
#     """)
#
#     conn.commit()
#     conn.close()
#
#
# def insert_student(first, last, cnic, dob, gender):
#     conn = get_connection()
#     cur = conn.cursor()
#
#     cur.execute("""
#         INSERT INTO student (first_name, last_name, cnic, dob, gender)
#         VALUES (?, ?, ?, ?, ?)
#     """, (first, last, cnic, dob, gender))
#
#     conn.commit()
#     student_id = cur.lastrowid   # ✅ FIX: return ID
#     conn.close()
#
#     return student_id
#
#
# def get_all_students():
#     conn = get_connection()
#     cur = conn.cursor()
#
#     cur.execute("SELECT * FROM student")
#     rows = cur.fetchall()
#
#     conn.close()
#     return rows
#
#
# def delete_student(student_id):
#     conn = get_connection()
#     cur = conn.cursor()
#
#     cur.execute("DELETE FROM student WHERE id=?", (student_id,))
#     conn.commit()
#     conn.close()
#
#
# # Create table automatically
# create_table()
#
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
