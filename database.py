import sqlite3
import hashlib
import os
from datetime import datetime

DB_PATH = "hacktrack.db"

def get_connection():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn

def hash_password(password: str) -> str:
    return hashlib.sha256(password.encode()).hexdigest()

def init_db():
    conn = get_connection()
    c = conn.cursor()

    c.execute("""
        CREATE TABLE IF NOT EXISTS students (
            student_id TEXT PRIMARY KEY,
            name TEXT NOT NULL,
            department TEXT NOT NULL,
            skills TEXT DEFAULT '',
            interests TEXT DEFAULT '',
            password TEXT NOT NULL,
            year TEXT DEFAULT '2nd Year',
            email TEXT DEFAULT ''
        )
    """)

    c.execute("""
        CREATE TABLE IF NOT EXISTS faculty (
            faculty_id TEXT PRIMARY KEY,
            name TEXT NOT NULL,
            department TEXT NOT NULL,
            password TEXT NOT NULL,
            email TEXT DEFAULT ''
        )
    """)

    c.execute("""
        CREATE TABLE IF NOT EXISTS hod (
            hod_id TEXT PRIMARY KEY,
            name TEXT NOT NULL,
            department TEXT NOT NULL,
            password TEXT NOT NULL,
            email TEXT DEFAULT ''
        )
    """)

    c.execute("""
        CREATE TABLE IF NOT EXISTS hackathons (
            hackathon_id TEXT PRIMARY KEY,
            name TEXT NOT NULL,
            deadline TEXT NOT NULL,
            skills_required TEXT DEFAULT '',
            description TEXT DEFAULT '',
            organizer TEXT DEFAULT '',
            prize TEXT DEFAULT '',
            mode TEXT DEFAULT 'Online',
            domain TEXT DEFAULT 'General'
        )
    """)

    c.execute("""
        CREATE TABLE IF NOT EXISTS participation (
            participation_id INTEGER PRIMARY KEY AUTOINCREMENT,
            student_id TEXT NOT NULL,
            hackathon_id TEXT NOT NULL,
            team_name TEXT DEFAULT '',
            role TEXT DEFAULT '',
            status TEXT DEFAULT 'Registered',
            result TEXT DEFAULT 'Pending',
            registered_at TEXT DEFAULT '',
            FOREIGN KEY (student_id) REFERENCES students(student_id),
            FOREIGN KEY (hackathon_id) REFERENCES hackathons(hackathon_id)
        )
    """)

    c.execute("""
        CREATE TABLE IF NOT EXISTS ideas (
            idea_id INTEGER PRIMARY KEY AUTOINCREMENT,
            student_id TEXT NOT NULL,
            domain TEXT DEFAULT '',
            idea_text TEXT NOT NULL,
            created_at TEXT DEFAULT '',
            FOREIGN KEY (student_id) REFERENCES students(student_id)
        )
    """)

    conn.commit()
    seed_data(conn)
    conn.close()

def seed_data(conn):
    c = conn.cursor()

    # Seed students
    students = [
        ("S001", "Arjun Kumar", "CSE", "Python,Machine Learning,Deep Learning", "AI,Healthcare,Robotics", hash_password("student123"), "3rd Year", "arjun@college.edu"),
        ("S002", "Priya Sharma", "CSE", "React,Node.js,MongoDB", "Web Dev,FinTech,EdTech", hash_password("student123"), "3rd Year", "priya@college.edu"),
        ("S003", "Rahul Verma", "ECE", "Embedded Systems,IoT,C++", "IoT,Smart Cities,Agriculture", hash_password("student123"), "4th Year", "rahul@college.edu"),
        ("S004", "Sneha Patel", "IT", "Flutter,Firebase,Dart", "Mobile Apps,HealthTech,EdTech", hash_password("student123"), "2nd Year", "sneha@college.edu"),
        ("S005", "Karan Singh", "CSE", "Data Science,SQL,Tableau", "Analytics,Finance,Sports", hash_password("student123"), "4th Year", "karan@college.edu"),
    ]
    for s in students:
        c.execute("INSERT OR IGNORE INTO students VALUES (?,?,?,?,?,?,?,?)", s)

    # Seed faculty
    faculty = [
        ("F001", "Dr. Meera Nair", "CSE", hash_password("faculty123"), "meera@college.edu", "Associate Professor"),
        ("F002", "Prof. Suresh Babu", "ECE", hash_password("faculty123"), "suresh@college.edu", "Professor"),
        ("F003", "Dr. Kavitha Raj", "IT", hash_password("faculty123"), "kavitha@college.edu", "Assistant Professor"),
    ]
    for f in faculty:
        c.execute("INSERT OR IGNORE INTO faculty (faculty_id,name,department,password,email) VALUES (?,?,?,?,?)", f[:5])

    # Seed HOD
    hods = [
        ("H001", "Dr. Ramesh Chandran", "CSE", hash_password("hod123"), "ramesh.hod@college.edu"),
        ("H002", "Dr. Lakshmi Priya", "ECE", hash_password("hod123"), "lakshmi.hod@college.edu"),
    ]
    for h in hods:
        c.execute("INSERT OR IGNORE INTO hod (hod_id,name,department,password,email) VALUES (?,?,?,?,?)", h)

    # Seed hackathons
    hackathons = [
        ("H001", "Smart India Hackathon 2025", "2025-08-30", "Python,ML,AI,Web Dev", "India's biggest student hackathon. Solve national problems.", "AICTE", "₹1,00,000", "Hybrid", "GovTech"),
        ("H002", "HackMIT 2025", "2025-09-15", "AI,Blockchain,Web3,Cloud", "International hackathon by MIT students.", "MIT", "$10,000", "Online", "General"),
        ("H003", "Google Solution Challenge", "2025-07-31", "Flutter,Firebase,Google Cloud", "Build for the UN Sustainable Development Goals.", "Google", "Mentorship + Prizes", "Online", "Sustainability"),
        ("H004", "Hack The Box CTF", "2025-08-10", "Cybersecurity,Networking,Linux", "Competitive cybersecurity hackathon.", "HackTheBox", "$5,000", "Online", "Security"),
        ("H005", "Healthcare AI Hackathon", "2025-09-01", "ML,Deep Learning,Python,Healthcare", "AI solutions for healthcare challenges.", "Apollo Hospitals", "₹50,000", "Online", "Healthcare"),
        ("H006", "FinTech Revolution 2025", "2025-10-05", "Blockchain,Python,React,Finance", "Build next-gen financial solutions.", "NASSCOM", "₹75,000", "Hybrid", "FinTech"),
        ("H007", "Climate Tech Challenge", "2025-08-20", "IoT,Data Science,Python,Sustainability", "Hack for a greener planet.", "UNDP India", "$7,500", "Online", "ClimaTech"),
        ("H008", "EdTech Innovation Sprint", "2025-07-25", "React,Node.js,AI,Education", "Reinvent the future of learning.", "BYJU's", "₹30,000", "Online", "EdTech"),
    ]
    for h in hackathons:
        c.execute("INSERT OR IGNORE INTO hackathons VALUES (?,?,?,?,?,?,?,?,?)", h)

    # Seed participation
    participations = [
        ("S001", "H001", "InnovatorsAI", "ML Engineer", "Won", "Winner"),
        ("S001", "H002", "CodeCraft", "Team Lead", "Submitted", "Runner-up"),
        ("S001", "H005", "HealthBots", "ML Engineer", "In Progress", "Pending"),
        ("S002", "H003", "WebWizards", "Frontend Developer", "Won", "Winner"),
        ("S002", "H008", "EduNova", "Team Lead", "Submitted", "Pending"),
        ("S003", "H004", "CyberElite", "Backend Developer", "Lost", "Participant"),
        ("S003", "H007", "GreenTech", "Team Lead", "Won", "Winner"),
        ("S004", "H008", "MobileMinds", "Frontend Developer", "Registered", "Pending"),
        ("S005", "H001", "DataDriven", "Data Analyst", "Won", "Top 10"),
        ("S005", "H006", "FinForce", "Data Analyst", "Submitted", "Pending"),
    ]
    for i, p in enumerate(participations, 1):
        c.execute("""
            INSERT OR IGNORE INTO participation (participation_id, student_id, hackathon_id, team_name, role, status, result, registered_at)
            VALUES (?,?,?,?,?,?,?,?)
        """, (i, p[0], p[1], p[2], p[3], p[4], p[5], "2025-06-01"))

    conn.commit()

# Auth functions
def authenticate_student(student_id, password):
    conn = get_connection()
    c = conn.cursor()
    c.execute("SELECT * FROM students WHERE student_id=? AND password=?", (student_id, hash_password(password)))
    row = c.fetchone()
    conn.close()
    return dict(row) if row else None

def authenticate_faculty(faculty_id, password):
    conn = get_connection()
    c = conn.cursor()
    c.execute("SELECT * FROM faculty WHERE faculty_id=? AND password=?", (faculty_id, hash_password(password)))
    row = c.fetchone()
    conn.close()
    return dict(row) if row else None

def authenticate_hod(hod_id, password):
    conn = get_connection()
    c = conn.cursor()
    c.execute("SELECT * FROM hod WHERE hod_id=? AND password=?", (hod_id, hash_password(password)))
    row = c.fetchone()
    conn.close()
    return dict(row) if row else None

def get_all_hackathons():
    conn = get_connection()
    c = conn.cursor()
    c.execute("SELECT * FROM hackathons")
    rows = c.fetchall()
    conn.close()
    return [dict(r) for r in rows]

def get_student_participations(student_id):
    conn = get_connection()
    c = conn.cursor()
    c.execute("""
        SELECT p.*, h.name as hackathon_name, h.deadline, h.domain, h.prize
        FROM participation p
        JOIN hackathons h ON p.hackathon_id = h.hackathon_id
        WHERE p.student_id = ?
        ORDER BY p.participation_id DESC
    """, (student_id,))
    rows = c.fetchall()
    conn.close()
    return [dict(r) for r in rows]

def register_hackathon(student_id, hackathon_id, team_name, role):
    conn = get_connection()
    c = conn.cursor()
    c.execute("SELECT * FROM participation WHERE student_id=? AND hackathon_id=?", (student_id, hackathon_id))
    if c.fetchone():
        conn.close()
        return False, "Already registered for this hackathon"
    c.execute("""
        INSERT INTO participation (student_id, hackathon_id, team_name, role, status, result, registered_at)
        VALUES (?,?,?,?,'Registered','Pending',?)
    """, (student_id, hackathon_id, team_name, role, datetime.now().strftime("%Y-%m-%d")))
    conn.commit()
    conn.close()
    return True, "Successfully registered!"

def update_participation_status(participation_id, status, result=None):
    conn = get_connection()
    c = conn.cursor()
    if result:
        c.execute("UPDATE participation SET status=?, result=? WHERE participation_id=?", (status, result, participation_id))
    else:
        c.execute("UPDATE participation SET status=? WHERE participation_id=?", (status, participation_id))
    conn.commit()
    conn.close()

def save_idea(student_id, domain, idea_text):
    conn = get_connection()
    c = conn.cursor()
    c.execute("""
        INSERT INTO ideas (student_id, domain, idea_text, created_at)
        VALUES (?,?,?,?)
    """, (student_id, domain, idea_text, datetime.now().strftime("%Y-%m-%d %H:%M")))
    conn.commit()
    conn.close()

def get_student_ideas(student_id):
    conn = get_connection()
    c = conn.cursor()
    c.execute("SELECT * FROM ideas WHERE student_id=? ORDER BY created_at DESC", (student_id,))
    rows = c.fetchall()
    conn.close()
    return [dict(r) for r in rows]

def get_all_students():
    conn = get_connection()
    c = conn.cursor()
    c.execute("SELECT * FROM students")
    rows = c.fetchall()
    conn.close()
    return [dict(r) for r in rows]

def get_all_participations():
    conn = get_connection()
    c = conn.cursor()
    c.execute("""
        SELECT p.*, s.name as student_name, s.department, h.name as hackathon_name, h.domain
        FROM participation p
        JOIN students s ON p.student_id = s.student_id
        JOIN hackathons h ON p.hackathon_id = h.hackathon_id
    """)
    rows = c.fetchall()
    conn.close()
    return [dict(r) for r in rows]

def get_department_analytics(department=None):
    conn = get_connection()
    c = conn.cursor()
    if department:
        c.execute("""
            SELECT s.name, s.department, p.status, p.result, h.name as hackathon_name
            FROM participation p
            JOIN students s ON p.student_id = s.student_id
            JOIN hackathons h ON p.hackathon_id = h.hackathon_id
            WHERE s.department = ?
        """, (department,))
    else:
        c.execute("""
            SELECT s.name, s.department, p.status, p.result, h.name as hackathon_name
            FROM participation p
            JOIN students s ON p.student_id = s.student_id
            JOIN hackathons h ON p.hackathon_id = h.hackathon_id
        """)
    rows = c.fetchall()
    conn.close()
    return [dict(r) for r in rows]

if __name__ == "__main__":
    init_db()
    print("Database initialized successfully!")

# ─── Registration Functions ────────────────────────────────────────────────────

def generate_student_id() -> str:
    """Auto-generate next Student ID like S006, S007..."""
    conn = get_connection()
    c = conn.cursor()
    c.execute("SELECT student_id FROM students WHERE student_id LIKE 'S%' ORDER BY student_id DESC LIMIT 1")
    row = c.fetchone()
    conn.close()
    if row:
        try:
            last_num = int(dict(row)["student_id"][1:])
            return f"S{str(last_num + 1).zfill(3)}"
        except Exception:
            pass
    return "S006"

def register_new_student(name, department, year, email, skills, interests, password) -> tuple:
    """Register a brand new student. Returns (success, student_id_or_error)."""
    if not name.strip() or not password.strip():
        return False, "Name and password are required."
    conn = get_connection()
    c = conn.cursor()
    # Check duplicate email
    if email.strip():
        c.execute("SELECT student_id FROM students WHERE email=?", (email.strip(),))
        if c.fetchone():
            conn.close()
            return False, "An account with this email already exists."
    student_id = generate_student_id()
    try:
        c.execute("""
            INSERT INTO students (student_id, name, department, skills, interests, password, year, email)
            VALUES (?,?,?,?,?,?,?,?)
        """, (student_id, name.strip(), department, skills.strip(), interests.strip(),
              hash_password(password), year, email.strip()))
        conn.commit()
        conn.close()
        return True, student_id
    except Exception as e:
        conn.close()
        return False, str(e)

def faculty_add_student(name, department, year, email, skills, interests, password) -> tuple:
    """Faculty/HOD manually adds a student. Same logic, separate entry point for clarity."""
    return register_new_student(name, department, year, email, skills, interests, password)

def delete_student(student_id: str) -> bool:
    """HOD/Faculty can remove a student."""
    conn = get_connection()
    c = conn.cursor()
    c.execute("DELETE FROM students WHERE student_id=?", (student_id,))
    conn.commit()
    conn.close()
    return True

def update_student_profile(student_id, skills, interests, year, email) -> bool:
    """Student updates their own profile."""
    conn = get_connection()
    c = conn.cursor()
    c.execute("""
        UPDATE students SET skills=?, interests=?, year=?, email=?
        WHERE student_id=?
    """, (skills, interests, year, email, student_id))
    conn.commit()
    conn.close()
    return True

def get_students_by_department(department: str) -> list:
    conn = get_connection()
    c = conn.cursor()
    c.execute("SELECT * FROM students WHERE department=? ORDER BY name", (department,))
    rows = c.fetchall()
    conn.close()
    return [dict(r) for r in rows]

# ─── Super Admin Functions ─────────────────────────────────────────────────────

def init_super_admin(conn):
    """Create super_admin table and seed default admin."""
    c = conn.cursor()
    c.execute("""
        CREATE TABLE IF NOT EXISTS super_admin (
            admin_id TEXT PRIMARY KEY,
            name TEXT NOT NULL,
            password TEXT NOT NULL,
            email TEXT DEFAULT ''
        )
    """)
    c.execute("INSERT OR IGNORE INTO super_admin VALUES (?,?,?,?)",
              ("ADMIN", "Super Admin", hash_password("admin@123"), "admin@hacktrack.ai"))
    conn.commit()

def authenticate_admin(admin_id, password):
    conn = get_connection()
    c = conn.cursor()
    # ensure table exists
    c.execute("""CREATE TABLE IF NOT EXISTS super_admin (
        admin_id TEXT PRIMARY KEY, name TEXT NOT NULL,
        password TEXT NOT NULL, email TEXT DEFAULT '')""")
    c.execute("INSERT OR IGNORE INTO super_admin VALUES (?,?,?,?)",
              ("ADMIN", "Super Admin", hash_password("admin@123"), "admin@hacktrack.ai"))
    conn.commit()
    c.execute("SELECT * FROM super_admin WHERE admin_id=? AND password=?",
              (admin_id, hash_password(password)))
    row = c.fetchone()
    conn.close()
    return dict(row) if row else None

def generate_faculty_id() -> str:
    conn = get_connection()
    c = conn.cursor()
    c.execute("SELECT faculty_id FROM faculty WHERE faculty_id LIKE 'F%' ORDER BY faculty_id DESC LIMIT 1")
    row = c.fetchone()
    conn.close()
    if row:
        try:
            return f"F{str(int(dict(row)['faculty_id'][1:]) + 1).zfill(3)}"
        except Exception:
            pass
    return "F004"

def generate_hod_id() -> str:
    conn = get_connection()
    c = conn.cursor()
    c.execute("SELECT hod_id FROM hod WHERE hod_id LIKE 'H%' ORDER BY hod_id DESC LIMIT 1")
    row = c.fetchone()
    conn.close()
    if row:
        try:
            return f"H{str(int(dict(row)['hod_id'][1:]) + 1).zfill(3)}"
        except Exception:
            pass
    return "H003"

def add_faculty(name, department, email, designation, password) -> tuple:
    if not name.strip() or not password.strip():
        return False, "Name and password are required."
    conn = get_connection()
    c = conn.cursor()
    # Add designation column if missing
    try:
        c.execute("ALTER TABLE faculty ADD COLUMN designation TEXT DEFAULT ''")
        conn.commit()
    except Exception:
        pass
    faculty_id = generate_faculty_id()
    try:
        c.execute("""INSERT INTO faculty (faculty_id, name, department, password, email)
                     VALUES (?,?,?,?,?)""",
                  (faculty_id, name.strip(), department, hash_password(password), email.strip()))
        conn.commit()
        conn.close()
        return True, faculty_id
    except Exception as e:
        conn.close()
        return False, str(e)

def add_hod(name, department, email, designation, password) -> tuple:
    if not name.strip() or not password.strip():
        return False, "Name and password are required."
    conn = get_connection()
    c = conn.cursor()
    try:
        c.execute("ALTER TABLE hod ADD COLUMN designation TEXT DEFAULT ''")
        conn.commit()
    except Exception:
        pass
    hod_id = generate_hod_id()
    try:
        c.execute("""INSERT INTO hod (hod_id, name, department, password, email)
                     VALUES (?,?,?,?,?)""",
                  (hod_id, name.strip(), department, hash_password(password), email.strip()))
        conn.commit()
        conn.close()
        return True, hod_id
    except Exception as e:
        conn.close()
        return False, str(e)

def get_all_faculty():
    conn = get_connection()
    c = conn.cursor()
    c.execute("SELECT faculty_id, name, department, email FROM faculty ORDER BY name")
    rows = c.fetchall()
    conn.close()
    return [dict(r) for r in rows]

def get_all_hods():
    conn = get_connection()
    c = conn.cursor()
    c.execute("SELECT hod_id, name, department, email FROM hod ORDER BY name")
    rows = c.fetchall()
    conn.close()
    return [dict(r) for r in rows]

def delete_faculty(faculty_id: str):
    conn = get_connection()
    c = conn.cursor()
    c.execute("DELETE FROM faculty WHERE faculty_id=?", (faculty_id,))
    conn.commit()
    conn.close()

def delete_hod(hod_id: str):
    conn = get_connection()
    c = conn.cursor()
    c.execute("DELETE FROM hod WHERE hod_id=?", (hod_id,))
    conn.commit()
    conn.close()
