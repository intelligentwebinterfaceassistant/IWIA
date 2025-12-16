import sqlite3

# Create database file
conn = sqlite3.connect('college.db')
cur = conn.cursor()

# Create students table
cur.execute('''
CREATE TABLE IF NOT EXISTS students (
    student_id TEXT PRIMARY KEY,
    password TEXT,
    name TEXT,
    class TEXT,
    age INTEGER,
    father TEXT,
    mother TEXT
)
''')

# Create marks table
cur.execute('''
CREATE TABLE IF NOT EXISTS marks (
    student_id TEXT,
    subject TEXT,
    marks INTEGER
)
''')

# Create attendance table
cur.execute('''
CREATE TABLE IF NOT EXISTS attendance (
    student_id TEXT,
    working_days INTEGER,
    present INTEGER
)
''')

# Insert demo student
cur.execute('''
INSERT OR REPLACE INTO students 
VALUES ('student01','password123','Varsha Reddy',
        'B.Sc Computer Science & AI',20,
        'Suresh Reddy','Lakshmi Reddy')
''')

# Insert attendance
cur.execute('''
INSERT OR REPLACE INTO attendance 
VALUES ('student01',100,90)
''')

# Insert marks
marks_data = [
    ('student01','English',85),
    ('student01','Hindi',78),
    ('student01','Mathematics',92),
    ('student01','Science',88),
    ('student01','Social',81)
]

cur.execute("DELETE FROM marks")
cur.executemany("INSERT INTO marks VALUES (?,?,?)", marks_data)

# Save and close
conn.commit()
conn.close()

print("✅ Database created successfully (college.db)")
