import sqlite3
from pathlib import Path

class Repository:
    def __init__(self, db_path="data/hostel.db"):
        Path(db_path).parent.mkdir(parents=True, exist_ok=True)
        self.db_path = db_path
        self.initialize()

    def connect(self):
        con = sqlite3.connect(self.db_path)
        con.row_factory = sqlite3.Row
        con.execute("PRAGMA foreign_keys = ON")
        return con

    def initialize(self):
        with self.connect() as con:
            con.executescript("""
            CREATE TABLE IF NOT EXISTS students (
                student_id TEXT PRIMARY KEY,
                name TEXT NOT NULL,
                phone TEXT DEFAULT ''
            );
            CREATE TABLE IF NOT EXISTS rooms (
                room_id TEXT PRIMARY KEY,
                capacity INTEGER NOT NULL CHECK(capacity > 0)
            );
            CREATE TABLE IF NOT EXISTS allocations (
                allocation_id INTEGER PRIMARY KEY AUTOINCREMENT,
                student_id TEXT NOT NULL REFERENCES students(student_id),
                room_id TEXT NOT NULL REFERENCES rooms(room_id),
                active INTEGER NOT NULL DEFAULT 1 CHECK(active IN (0,1))
            );
            CREATE UNIQUE INDEX IF NOT EXISTS one_active_room_per_student
            ON allocations(student_id) WHERE active = 1;
            CREATE TABLE IF NOT EXISTS complaints (
                complaint_id TEXT PRIMARY KEY,
                student_id TEXT NOT NULL REFERENCES students(student_id),
                description TEXT NOT NULL,
                status TEXT NOT NULL DEFAULT 'open'
                    CHECK(status IN ('open','in progress','resolved'))
            );
            """)

    def add_student(self, student_id, name, phone=""):
        with self.connect() as con:
            con.execute("INSERT INTO students VALUES (?, ?, ?)",
                        (student_id, name, phone))

    def add_room(self, room_id, capacity):
        with self.connect() as con:
            con.execute("INSERT INTO rooms(room_id, capacity) VALUES (?, ?)",
                        (room_id, capacity))

    def get_student(self, student_id):
        with self.connect() as con:
            return con.execute("SELECT * FROM students WHERE student_id=?",
                               (student_id,)).fetchone()

    def get_room(self, room_id):
        with self.connect() as con:
            return con.execute("SELECT * FROM rooms WHERE room_id=?",
                               (room_id,)).fetchone()

    def active_allocation(self, student_id):
        with self.connect() as con:
            return con.execute(
                "SELECT * FROM allocations WHERE student_id=? AND active=1",
                (student_id,)).fetchone()

    def room_occupancy(self, room_id):
        with self.connect() as con:
            return con.execute(
                "SELECT COUNT(*) FROM allocations WHERE room_id=? AND active=1",
                (room_id,)).fetchone()[0]

    def allocate(self, student_id, room_id):
        with self.connect() as con:
            con.execute(
                "INSERT INTO allocations(student_id, room_id, active) VALUES (?, ?, 1)",
                (student_id, room_id))

    def release(self, student_id):
        with self.connect() as con:
            cur = con.execute(
                "UPDATE allocations SET active=0 WHERE student_id=? AND active=1",
                (student_id,))
            return cur.rowcount

    def list_allocations(self):
        with self.connect() as con:
            return con.execute("""
                SELECT a.allocation_id, a.student_id, s.name, a.room_id
                FROM allocations a JOIN students s ON s.student_id=a.student_id
                WHERE a.active=1 ORDER BY a.room_id, a.student_id
            """).fetchall()

    def add_complaint(self, complaint_id, student_id, description):
        with self.connect() as con:
            con.execute(
                "INSERT INTO complaints(complaint_id, student_id, description) VALUES (?, ?, ?)",
                (complaint_id, student_id, description))

    def update_complaint(self, complaint_id, status):
        with self.connect() as con:
            cur = con.execute("UPDATE complaints SET status=? WHERE complaint_id=?",
                              (status, complaint_id))
            return cur.rowcount

    def list_complaints(self):
        with self.connect() as con:
            return con.execute("""
                SELECT c.complaint_id, c.student_id, s.name, c.description, c.status
                FROM complaints c JOIN students s ON s.student_id=c.student_id
                ORDER BY c.complaint_id
            """).fetchall()

    def vacancy_report(self):
        with self.connect() as con:
            return con.execute("""
                SELECT r.room_id, r.capacity,
                       COUNT(a.allocation_id) AS occupied,
                       r.capacity - COUNT(a.allocation_id) AS vacant
                FROM rooms r
                LEFT JOIN allocations a
                  ON a.room_id=r.room_id AND a.active=1
                GROUP BY r.room_id, r.capacity
                ORDER BY r.room_id
            """).fetchall()
