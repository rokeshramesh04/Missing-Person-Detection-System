import sqlite3
import pickle
import hashlib
import os
from datetime import datetime

DB_NAME = os.path.abspath(
    os.path.join(os.path.dirname(__file__), "..", "missing_person_system.db")
)

#---------------- DATABASE CONNECTION ----------------

def connect():
    return sqlite3.connect(DB_NAME, check_same_thread=False)

#---------------- INITIALIZE DATABASE ----------------

def init_db():

    conn = connect()
    cur = conn.cursor()

# ---------- USERS TABLE ----------
    cur.execute("""
CREATE TABLE IF NOT EXISTS users(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT,
    email TEXT UNIQUE,
    password TEXT,
    created_at TEXT
)
""")

# ---------- CASES TABLE ----------
    cur.execute("""
CREATE TABLE IF NOT EXISTS cases(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT,
    age INTEGER,
    gender TEXT,
    identification_mark TEXT,
    last_seen TEXT,
    city TEXT,
    description TEXT,
    contact TEXT,
    photo_path TEXT,
    face_encoding BLOB,
    status TEXT,
    reported_by TEXT,
    created_at TEXT
)
""")

    conn.commit()
    conn.close()
#---------------- CREATE USER ----------------

def create_user(name, email, password):

    conn = connect()
    cur = conn.cursor()

    hashed = hashlib.sha256(password.encode()).hexdigest()

    cur.execute(
    "INSERT INTO users(name,email,password,created_at) VALUES(?,?,?,?)",
    (
        name,
        email,
        hashed,
        datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    )
)

    conn.commit()
    conn.close()
#---------------- LOGIN USER ----------------

def login_user(email, password):

     conn = connect()
     cur = conn.cursor()

     hashed = hashlib.sha256(password.encode()).hexdigest()

     cur.execute(
    "SELECT * FROM users WHERE email=? AND password=?",
    (email, hashed)
)

     user = cur.fetchone()

     conn.close()

     return user
#---------------- REGISTER CASE ----------------

def insert_case(
name,
age,
gender,
identification_mark,
last_seen,
city,
description,
contact,
photo_path,
face_encoding,
reported_by,
status="pending"
):

    conn = connect()
    cur = conn.cursor()

    encoding_blob = None

    if face_encoding is not None:
        encoding_blob = pickle.dumps(face_encoding)

    cur.execute("""
INSERT INTO cases(
    name,
    age,
    gender,
    identification_mark,
    last_seen,
    city,
    description,
    contact,
    photo_path,
    face_encoding,
    status,
    reported_by,
    created_at
)
VALUES(?,?,?,?,?,?,?,?,?,?,?,?,?)
""",
(
    name,
    age,
    gender,
    identification_mark,
    last_seen,
    city,
    description,
    contact,
    photo_path,
    encoding_blob,
    status,
    reported_by,
    datetime.now().strftime("%Y-%m-%d %H:%M:%S")
))

    conn.commit() 
    conn.close()
#---------------- GET ALL CASES ----------------

def get_all_cases():

    conn = connect()
    cur = conn.cursor()

    cur.execute("SELECT * FROM cases")

    rows = cur.fetchall()

    conn.close()

    return rows
#---------------- LOAD FACE ENCODINGS ----------------

def get_face_encodings():
    conn = connect()
    cur = conn.cursor()

    cur.execute("""
SELECT id, name, face_encoding
FROM cases
WHERE face_encoding IS NOT NULL
""")

    rows = cur.fetchall()

    conn.close()

    encodings = []
    persons = []

    for r in rows:

        try:

            encodings.append(pickle.loads(r[2]))
            persons.append(r)

        except:

            pass

    return encodings, persons
#---------------- REFRESH FACE ENCODING ----------------

def update_face_encoding(case_id, face_encoding):

    conn = connect()
    cur = conn.cursor()

    encoding_blob = pickle.dumps(face_encoding) if face_encoding is not None else None

    cur.execute(
        "UPDATE cases SET face_encoding=? WHERE id=?",
        (encoding_blob, case_id)
    )

    conn.commit()
    conn.close()
#---------------- UPDATE CASE STATUS ----------------

def update_status(case_id, new_status):

    conn = connect()
    cur = conn.cursor()

    cur.execute(
    "UPDATE cases SET status=? WHERE id=?",
    (new_status, case_id)
)

    conn.commit()
    conn.close()
#---------------- GET SINGLE CASE ----------------

def get_case(case_id):

    conn = connect()
    cur = conn.cursor()

    cur.execute(
    "SELECT * FROM cases WHERE id=?",
    (case_id,)
)

    row = cur.fetchone()

    conn.close()

    return row
#-----------------DELETE-----------------------
def delete_case(case_id):

    conn = connect()
    cur = conn.cursor()

    cur.execute(
        "DELETE FROM cases WHERE id=?",
        (case_id,)
    )

    conn.commit()
    conn.close()
