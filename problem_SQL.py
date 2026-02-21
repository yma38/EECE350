import sqlite3

DB_FILE = "students.db"

def create_tables(conn: sqlite3.Connection):
    cur = conn.cursor()
    cur.execute("PRAGMA foreign_keys = ON;")

    cur.execute("""
        CREATE TABLE IF NOT EXISTS student (
            student_id INTEGER PRIMARY KEY,
            name TEXT NOT NULL,
            age INTEGER NOT NULL
        );
    """)

    cur.execute("""
        CREATE TABLE IF NOT EXISTS registered_courses (
            student_id INTEGER NOT NULL,
            course_id INTEGER NOT NULL,
            PRIMARY KEY (student_id, course_id),
            FOREIGN KEY (student_id) REFERENCES student(student_id)
                ON DELETE CASCADE ON UPDATE CASCADE
        );
    """)

    # grades table 
    cur.execute("""
        CREATE TABLE IF NOT EXISTS grades (
            student_id INTEGER NOT NULL,
            course_id INTEGER NOT NULL,
            grade REAL NOT NULL,
            PRIMARY KEY (student_id, course_id),
            FOREIGN KEY (student_id) REFERENCES student(student_id)
                ON DELETE CASCADE ON UPDATE CASCADE
        );
    """)

    conn.commit()

def seed_data(conn: sqlite3.Connection):
    cur = conn.cursor()

    # Students
    cur.execute("INSERT OR IGNORE INTO student (student_id, name, age) VALUES (?, ?, ?)", (1, "Ali", 20))
    cur.execute("INSERT OR IGNORE INTO student (student_id, name, age) VALUES (?, ?, ?)", (2, "Sara", 21))

    # Registered courses
    regs = [
        (1, 101), (1, 102), (1, 103),
        (2, 101)
    ]
    cur.executemany("INSERT OR IGNORE INTO registered_courses (student_id, course_id) VALUES (?, ?)", regs)


    grades = [(1, 101, 78.5),(1, 102, 92.0),(1, 103, 88.0),(2, 101, 85.0)
    ]
    cur.executemany("INSERT OR IGNORE INTO grades (student_id, course_id, grade) VALUES (?, ?, ?)", grades)

    conn.commit()

def get_max_grade(conn: sqlite3.Connection, student_id: int):
    cur = conn.cursor()
    cur.execute("""SELECT student_id, course_id, gradeFROM gradesWHERE student_id = ?ORDER BY grade DESCLIMIT 1;""", (student_id,))
    return cur.fetchone()

def get_avg_grade(conn: sqlite3.Connection, student_id: int):
    cur = conn.cursor()
    cur.execute("""SELECT student_id, AVG(grade) AS avg_gradeFROM gradesWHERE student_id = ?GROUP BY student_id;""", (student_id,))
    return cur.fetchone()

def main():
    conn = sqlite3.connect(DB_FILE)
    conn.execute("PRAGMA foreign_keys = ON;")

    create_tables(conn)
    seed_data(conn)  

    student_id = 1  # can be modified to check other students avg and grades

    max_row = get_max_grade(conn, student_id)
    if max_row:
        print(f"MAX grade -> student_id={max_row[0]}, course_id={max_row[1]}, grade={max_row[2]}")
    else:
        print("No grades found for this student.")

    avg_row = get_avg_grade(conn, student_id)
    if avg_row:
        print(f"AVG grade -> student_id={avg_row[0]}, avg_grade={avg_row[1]:.2f}")
    else:
        print("No grades found for this student.")

    conn.close()

if __name__ == "__main__":
    main()