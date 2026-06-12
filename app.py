from flask import Flask, render_template, request, redirect, url_for, session
from flask_mysqldb import MySQL

app = Flask(__name__)
app.secret_key = 'student_management_secret'


# MySQL Configuration
app.config['MYSQL_HOST'] = '127.0.0.1'
app.config['MYSQL_USER'] = 'root'
app.config['MYSQL_PASSWORD'] = 'root'   # Your MySQL Password
app.config['MYSQL_DB'] = 'student_management'
app.config['MYSQL_PORT'] = 3307         # Your MySQL Port

mysql = MySQL(app)


# Login Route
@app.route('/login', methods=['GET', 'POST'])
def login():
    error = None

    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']

        if username == 'admin' and password == 'admin':
            session['logged_in'] = True
            return redirect(url_for('home'))
        else:
            error = 'Invalid Username or Password'

    return render_template('login.html', error=error)


# Logout Route
@app.route('/logout')
def logout():
    session.clear()
    return redirect(url_for('login'))


# Home Page - View Students
@app.route('/')
def home():
    if not session.get('logged_in'):
        return redirect(url_for('login'))

    cursor = mysql.connection.cursor()
    cursor.execute("SELECT * FROM students")
    students = cursor.fetchall()
    cursor.close()

    return render_template('students.html', students=students)


# Add Student
@app.route('/add', methods=['GET', 'POST'])
def add_student():
    if not session.get('logged_in'):
        return redirect(url_for('login'))

    if request.method == 'POST':
        name = request.form['name']
        age = request.form['age']
        department = request.form['department']
        email = request.form['email']
        phone = request.form['phone']

        cursor = mysql.connection.cursor()

        cursor.execute("""
            INSERT INTO students (name, age, department, email, phone)
            VALUES (%s, %s, %s, %s, %s)
        """, (name, age, department, email, phone))

        mysql.connection.commit()
        cursor.close()

        return redirect(url_for('home'))

    return render_template('add_student.html')


# Edit Student
@app.route('/edit/<int:id>', methods=['GET', 'POST'])
def edit_student(id):
    if not session.get('logged_in'):
        return redirect(url_for('login'))

    cursor = mysql.connection.cursor()

    if request.method == 'POST':
        name = request.form['name']
        age = request.form['age']
        department = request.form['department']
        email = request.form['email']
        phone = request.form['phone']

        cursor.execute("""
            UPDATE students
            SET name=%s,
                age=%s,
                department=%s,
                email=%s,
                phone=%s
            WHERE id=%s
        """, (name, age, department, email, phone, id))

        mysql.connection.commit()
        cursor.close()

        return redirect(url_for('home'))

    cursor.execute("SELECT * FROM students WHERE id=%s", (id,))
    student = cursor.fetchone()
    cursor.close()

    return render_template('edit_student.html', student=student)


# Delete Student
@app.route('/delete/<int:id>')
def delete_student(id):
    if not session.get('logged_in'):
        return redirect(url_for('login'))

    cursor = mysql.connection.cursor()

    cursor.execute("DELETE FROM students WHERE id=%s", (id,))
    mysql.connection.commit()

    cursor.close()

    return redirect(url_for('home'))


if __name__ == '__main__':
    app.run(debug=True)