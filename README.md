# Student Portal

A Flask web application where students can sign up, log in, view their marks and grade, and manage their profile. User data is stored in a MySQL database, and passwords are stored as secure hashes.

## Features

- User signup and login with hashed passwords (Werkzeug)
- Session-based authentication
- Dashboard showing marks and the calculated grade
- Update profile (username and email)
- Reset password
- Logout

## Tech Stack

| Layer     | Technology                     |
|-----------|--------------------------------|
| Backend   | Python, Flask                  |
| Database  | MySQL (via `flask-mysqldb`)    |
| Frontend  | HTML, CSS, Jinja2 templates    |

## Project Structure

```
student_portal/
├── app.py                  # Flask app and routes
├── static/
│   └── style.css           # Styling
└── templates/
    ├── base.html           # Base layout
    ├── home.html
    ├── signup.html
    ├── login.html
    ├── dashboard.html
    ├── update_profile.html
    └── reset_password.html
```

## Routes

| Route             | Methods   | Description                          |
|-------------------|-----------|--------------------------------------|
| `/`               | GET       | Home page                            |
| `/signup`         | GET, POST | Create a new account                 |
| `/login`          | GET, POST | Log in                               |
| `/dashboard`      | GET       | View marks and grade (login required)|
| `/update_profile` | GET, POST | Change username and email            |
| `/reset_password` | GET, POST | Set a new password                   |
| `/logout`         | GET       | Log out and clear the session        |

## Grading Scale

| Marks   | Grade |
|---------|-------|
| 90+     | O     |
| 80-89   | E     |
| 70-79   | A     |
| 60-69   | A     |
| 50-59   | C     |
| below 50| F     |

## Database Setup (MySQL)

1. Install MySQL and make sure the server is running.
2. Open the MySQL shell or Workbench and run:

```sql
CREATE DATABASE flask_auth;
USE flask_auth;

CREATE TABLE users (
    id       INT AUTO_INCREMENT PRIMARY KEY,
    username VARCHAR(100) NOT NULL,
    email    VARCHAR(150) NOT NULL UNIQUE,
    password VARCHAR(255) NOT NULL,
    marks    INT DEFAULT NULL
);
```

3. Marks are assigned directly in the database, for example:

```sql
UPDATE users SET marks = 85 WHERE email = 'student@example.com';
```

Useful queries:

```sql
SELECT id, username, email, marks FROM users;      -- view all users
DELETE FROM users WHERE id = 1;                    -- remove a user
```

## Getting Started

### Prerequisites

- Python 3.8+
- MySQL Server
- pip

### Installation

```bash
git clone https://github.com/adyapathak22/student_portal.git
cd student_portal
pip install flask flask-mysqldb
```

> On Windows, if `flask-mysqldb` fails to install, you can use `pip install mysqlclient` or a prebuilt wheel.

### Configuration

Open `app.py` and set your own MySQL details:

```python
app.config['MYSQL_HOST'] = '127.0.0.1'
app.config['MYSQL_USER'] = 'root'
app.config['MYSQL_PASSWORD'] = 'your_mysql_password'
app.config['MYSQL_DB'] = 'flask_auth'
```

### Run

```bash
python app.py
```

Then open `http://127.0.0.1:5000` in your browser.
