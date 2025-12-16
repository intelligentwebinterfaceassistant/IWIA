from flask import Flask, render_template, request, redirect, url_for, send_file
import sqlite3
from fpdf import FPDF
import json
import subprocess

app = Flask(__name__)

# =====================
# DATABASE CONNECTION
# =====================
def get_db():
    conn = sqlite3.connect('college.db')
    conn.row_factory = sqlite3.Row
    return conn

# =====================
# LOGIN
# =====================
@app.route('/', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        sid = request.form['student_id']
        pwd = request.form['password']

        conn = get_db()
        cur = conn.cursor()
        cur.execute(
            "SELECT * FROM students WHERE student_id=? AND password=?",
            (sid, pwd)
        )
        student = cur.fetchone()
        conn.close()

        if student:
            return redirect(url_for('dashboard', sid=sid))

    return render_template('login.html')

# =====================
# DASHBOARD
# =====================
@app.route('/dashboard/<sid>')
def dashboard(sid):
    conn = get_db()
    cur = conn.cursor()

    cur.execute("SELECT * FROM students WHERE student_id=?", (sid,))
    student = cur.fetchone()

    cur.execute("SELECT * FROM marks WHERE student_id=?", (sid,))
    marks = cur.fetchall()

    cur.execute("SELECT * FROM attendance WHERE student_id=?", (sid,))
    attendance = cur.fetchone()

    conn.close()

    return render_template(
        'dashboard.html',
        student=student,
        marks=marks,
        attendance=attendance
    )

# =====================
# AI ASSISTANT
# =====================
@app.route('/ai', methods=['POST'])
def ai():
    query = request.form['query'].lower()

    conn = get_db()
    cur = conn.cursor()

    # Attendance
    if 'attendance' in query:
        cur.execute(
            "SELECT present, working_days FROM attendance WHERE student_id='student01'"
        )
        a = cur.fetchone()
        conn.close()
        return f"Your attendance is {a['present']} out of {a['working_days']} days."

    # Subject-wise marks
    elif 'math' in query:
        cur.execute(
            "SELECT marks FROM marks WHERE student_id='student01' AND subject IN ('Maths','Mathematics')"
        )
        m = cur.fetchone()
        conn.close()
        return f"Your Mathematics marks are {m['marks']}."

    elif 'english' in query:
        cur.execute(
            "SELECT marks FROM marks WHERE student_id='student01' AND subject='English'"
        )
        m = cur.fetchone()
        conn.close()
        return f"Your English marks are {m['marks']}."

    elif 'science' in query:
        cur.execute(
            "SELECT marks FROM marks WHERE student_id='student01' AND subject='Science'"
        )
        m = cur.fetchone()
        conn.close()
        return f"Your Science marks are {m['marks']}."

    elif 'hindi' in query:
        cur.execute(
            "SELECT marks FROM marks WHERE student_id='student01' AND subject='Hindi'"
        )
        m = cur.fetchone()
        conn.close()
        return f"Your Hindi marks are {m['marks']}."

    elif 'social' in query:
        cur.execute(
            "SELECT marks FROM marks WHERE student_id='student01' AND subject='Social'"
        )
        m = cur.fetchone()
        conn.close()
        return f"Your Social marks are {m['marks']}."

    # Hall ticket
    elif 'hall ticket' in query:
        conn.close()
        return "Click the Download Hall Ticket button to get your PDF."

    # Exam registration (AI trigger)
    elif 'exam' in query or 'register' in query:
        conn.close()
        return "Exam registration automation started. Please wait..."

    else:
        conn.close()
        return (
            "Sorry, I didn't understand. "
            "Try: attendance, marks in maths, hall ticket, exam registration."
        )

# =====================
# HALL TICKET PDF
# =====================
@app.route('/hallticket/<sid>')
def hallticket(sid):
    conn = get_db()
    cur = conn.cursor()
    cur.execute("SELECT * FROM students WHERE student_id=?", (sid,))
    student = cur.fetchone()
    conn.close()

    pdf = FPDF()
    pdf.add_page()
    pdf.set_font("Arial", size=12)

    pdf.cell(0, 10, "ABC Institute of Technology", ln=True)
    pdf.cell(0, 10, "HALL TICKET", ln=True)
    pdf.ln(5)

    pdf.cell(0, 10, f"Name: {student['name']}", ln=True)
    pdf.cell(0, 10, f"Student ID: {student['student_id']}", ln=True)
    pdf.cell(0, 10, f"Class: {student['class']}", ln=True)

    pdf.output("hallticket.pdf")

    return send_file("hallticket.pdf", as_attachment=True)

# =====================
# EXAM REGISTRATION (FORM)
# =====================
@app.route('/register', methods=['POST'])
def register():
    subjects = request.form.getlist('subjects')
    return f"Exam registered successfully for subjects: {', '.join(subjects)}"

# =====================
# AI → AUTOMATION TRIGGER
# =====================
@app.route('/ai-login', methods=['POST'])
def ai_login():
    data = request.json
    with open("login.json", "w") as f:
        json.dump(data, f)

    subprocess.Popen(["py", "login_bot.py"])
    return "Login automation started"


# =====================
# MAIN
# =====================
if __name__ == '__main__':
    app.run(debug=True)

