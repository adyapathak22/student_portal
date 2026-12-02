from flask import Flask, render_template, request, redirect, session, flash
from flask_mysqldb import MySQL
from werkzeug.security import generate_password_hash, check_password_hash

app = Flask(__name__)
app.secret_key = "secret123"

# DATABASE CONFIG
app.config['MYSQL_HOST'] = '127.0.0.1'
app.config['MYSQL_USER'] = 'root'
app.config['MYSQL_PASSWORD'] = '123456789'
app.config['MYSQL_DB'] = 'flask_auth'

mysql = MySQL(app)


@app.route('/')
def home():
    return render_template('home.html')


@app.route('/signup', methods=['GET', 'POST'])
def signup():
    if request.method == 'POST':
        username = request.form['username']
        email = request.form['email']
        password = generate_password_hash(request.form['password'])

        cur = mysql.connection.cursor()
        cur.execute("INSERT INTO users(username,email,password) VALUES(%s,%s,%s)",
                    (username, email, password))
        mysql.connection.commit()
        cur.close()

        flash("Signup successful! Please login.")
        return redirect('/login')

    return render_template('signup.html')


@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        email = request.form['email']
        password = request.form['password']

        cur = mysql.connection.cursor()
        cur.execute("SELECT * FROM users WHERE email=%s", (email,))
        user = cur.fetchone()
        cur.close()

        if user and check_password_hash(user[3], password):
            session['user_id'] = user[0]
            session['username'] = user[1]
            return redirect('/dashboard')
        else:
            flash("Invalid email or password")

    return render_template('login.html')


@app.route('/dashboard')
def dashboard():
    if 'user_id' in session:
        cur = mysql.connection.cursor()
        cur.execute("SELECT marks FROM users WHERE id=%s", (session['user_id'],))
        result = cur.fetchone()
        cur.close()

        marks = result[0]

        # Calculate grade
        if marks is None:
            grade = "Not Assigned"
        elif marks >= 90:
            grade = "O"
        elif marks >= 80:
            grade = "E"
        elif marks >= 70:
            grade = "A"
        elif marks >= 60:
            grade = "A"
        elif marks >= 50:
            grade = "C"
        else:
            grade = "F"

        return render_template('dashboard.html', marks=marks, grade=grade)

    return redirect('/login')


@app.route('/logout')
def logout():
    session.clear()
    return redirect('/')

@app.route('/update_profile', methods=['GET', 'POST'])
def update_profile():
    if 'user_id' not in session:
        return redirect('/login')

    if request.method == 'POST':
        username = request.form['username']
        email = request.form['email']

        cur = mysql.connection.cursor()
        cur.execute("UPDATE users SET username=%s, email=%s WHERE id=%s",
                    (username, email, session['user_id']))
        mysql.connection.commit()
        cur.close()

        session['username'] = username
        flash("Profile updated successfully!")
        return redirect('/dashboard')

    return render_template('update_profile.html')


@app.route('/reset_password', methods=['GET', 'POST'])
def reset_password():
    if 'user_id' not in session:
        return redirect('/login')

    if request.method == 'POST':
        new_password = generate_password_hash(request.form['password'])

        cur = mysql.connection.cursor()
        cur.execute("UPDATE users SET password=%s WHERE id=%s",
                    (new_password, session['user_id']))
        mysql.connection.commit()
        cur.close()

        flash("Password updated successfully!")
        return redirect('/dashboard')

    return render_template('reset_password.html')


if __name__ == "__main__":
    app.run(debug=True)
    
