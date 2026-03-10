# Flask Bank Management System

A web-based **Bank Management System** built using **Python and Flask**.
This application simulates basic banking operations such as creating an account, depositing money, withdrawing funds, updating account details, and deleting accounts.

The project demonstrates **backend development, REST routing, template rendering, and simple data persistence using JSON**.

---

## Live Demo

https://flask-bank-system.onrender.com

---

## Features

* Create a new bank account
* Deposit money into an account
* Withdraw money from an account
* View account details
* Update user information
* Delete an account
* Simple banking dashboard interface

---

## Tech Stack

| Technology | Purpose                   |
| ---------- | ------------------------- |
| Python     | Core programming language |
| Flask      | Web framework             |
| HTML       | Frontend structure        |
| CSS        | Styling                   |
| JSON       | Lightweight data storage  |
| Gunicorn   | Production server         |
| Render     | Deployment platform       |

---

## Project Structure

```
flask-bank-system
│
├── app.py
├── bank.py
├── data.json
├── requirements.txt
├── Procfile
│
├── static
│   └── style.css
│
├── templates
│   ├── home.html
│   ├── create.html
│   ├── deposit.html
│   ├── withdraw.html
│   ├── details.html
│   ├── update.html
│   └── delete.html
```

---

## Installation

### 1. Clone the repository

```
git clone https://github.com/Anas-DataB/flask-bank-system.git
```

### 2. Navigate into the project folder

```
cd flask-bank-system
```

### 3. Install dependencies

```
pip install -r requirements.txt
```

### 4. Run the application

```
python app.py
```

### 5. Open in browser

```
http://127.0.0.1:5000
```

---

## Deployment

The application is deployed using **Render** with **Gunicorn** as the production server.

Build Command

```
pip install -r requirements.txt
```

Start Command

```
gunicorn app:app
```

---

## Learning Objectives

This project demonstrates:

* Building a backend application using Flask
* Handling HTTP routes and requests
* Template rendering with Jinja2
* Managing persistent data using JSON
* Structuring a full-stack Python web application
* Deploying a Flask application online

---

## Future Improvements

* Add user authentication and login system
* Implement transaction history
* Integrate SQLite database
* Improve UI with a modern dashboard design
* Add API endpoints for mobile integration

---

## Author

**Mohd Anas Ali Hamza**

Computer Science Student
Interested in Data, Backend Development, and Web Applications.

GitHub Profile
https://github.com/Anas-DataB

---
