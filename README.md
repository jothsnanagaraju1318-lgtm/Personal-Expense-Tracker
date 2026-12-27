
# Personal Expense Tracker

A full-stack web application built using Python Flask that helps users manage personal income, expenses, monthly budgets, and spending activities.

## Features

- User registration and secure login
- Add, edit, and delete income records
- Add, edit, and delete expense records
- Categorize expenses
- Filter expenses by month and category
- Filter expenses using start and end dates
- Monthly income and expense summaries
- Monthly budget management
- Budget usage and remaining balance
- Interactive expense breakdown charts
- Responsive dashboard using Bootstrap

## Technologies Used

- Python
- Flask
- Flask-Login
- Flask-SQLAlchemy
- SQLite
- HTML5
- CSS3
- Bootstrap
- JavaScript
- Chart.js

## Project Structure

```text
Personal-Expense-Tracker/
│
├── app.py
├── config.py
├── requirements.txt
├── README.md
│
├── models/
│   ├── __init__.py
│   ├── user.py
│   ├── expense.py
│   ├── income.py
│   └── budget.py
│
├── routes/
│   ├── __init__.py
│   ├── auth.py
│   ├── expenses.py
│   ├── income.py
│   ├── budget.py
│   └── dashboard.py
│
├── templates/
├── static/
│   ├── css/
│   ├── js/
│   └── images/
│
├── instance/
└── venv/
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/jothsnanagaraju1318-lgtm/Personal-Expense-Tracker.git
```

### 2. Open the project folder

```bash
cd Personal-Expense-Tracker
```

### 3. Create a virtual environment

```bash
python -m venv venv
```

### 4. Activate the virtual environment

Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

### 6. Run the application

```bash
python app.py
```

### 7. Open in your browser

```text
http://127.0.0.1:5000
```

## Database

The application uses SQLite for storing user accounts, income records, expenses, and monthly budgets.

The database tables are created automatically when the application starts.

## Future Improvements

- Export expense reports to PDF and Excel
- Add spending alerts
- Add monthly comparison reports
- Deploy the application online

## Author

Sai Jothsna

## License

This project is developed for educational purposes.
