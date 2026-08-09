# Expense Tracker

A console-based expense tracking application built with Python and MySQL, featuring secure authentication, expense and income management, budgeting, and financial reports.

## Features

### Authentication
- User registration
- Secure password hashing using bcrypt
- User login
- Logout functionality

### Category Management
- Add category
- View categories
- Update category
- Delete category

### Expense Management
- Add expense
- View expenses
- Delete expenses
- Category-based expense tracking

### Income Management
- Add income
- View income records
- Delete income records

### Budget Management
- Create budgets by category
- Set monthly budgets
- View budgets
- Delete budgets

### Financial Reports
- Total income
- Total expenses
- Current balance
- Category-wise expense report
- Budget vs. actual spending
- Remaining budget calculation

## Tech Stack

| Technology | Purpose |
|---|---|
| Python | Application development |
| MySQL | Database management |
| bcrypt | Password hashing |
| mysql-connector-python | MySQL connectivity |
| python-dotenv | Environment configuration |
| Git & GitHub | Version control |

## Project Structure

```text
expense-tracker/
│
├── config/
│   └── config.py
│
├── services/
│   ├── auth_service.py
│   ├── budget_service.py
│   ├── category_service.py
│   ├── database.py
│   ├── expense_service.py
│   ├── income_service.py
│   ├── menu.py
│   └── report_service.py
│
├── sql/
│   └── schema.sql
│
├── screenshots/
│   ├── login.png
│   ├── dashboard.png
│   ├── expenses.png
│   ├── budgets.png
│   └── reports.png
│
├── .env.example
├── .gitignore
├── LICENSE
├── main.py
├── README.md
└── requirements.txt
```

## Database

The application uses MySQL with the following tables:

- `users` — stores user login information
- `categories` — stores expense categories
- `expenses` — stores user expenses
- `income` — stores income records
- `budgets` — stores monthly category budgets

The complete database schema is available in:

```text
sql/schema.sql
```

## Installation

### 1. Clone the repository

```bash
git clone https://github.com/melitaagnes05/expense-tracker.git
cd expense-tracker
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

### 3. Activate the virtual environment

#### Windows

```bash
venv\Scripts\activate
```

#### macOS / Linux

```bash
source venv/bin/activate
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

## Environment Configuration

Create a `.env` file in the project root.

Use `.env.example` as the template:

```env
DB_HOST=localhost
DB_USER=root
DB_PASSWORD=your_mysql_password
DB_NAME=expense_tracker
```

Replace `your_mysql_password` with your local MySQL password.

**Do not commit the `.env` file to GitHub.**

## Database Setup

Make sure MySQL Server is running.

Create the database:

```sql
CREATE DATABASE expense_tracker;
```

Then execute the schema from:

```text
sql/schema.sql
```

The schema creates:

```text
users
categories
expenses
income
budgets
```

## Running the Application

After activating the virtual environment, run:

```bash
python main.py
```

The application starts with:

```text
==================================================
             EXPENSE TRACKER
==================================================
1. Login
2. Register
3. Exit
==================================================
```

After logging in, the dashboard provides access to:

```text
============================================================
                EXPENSE TRACKER
============================================================
1. Category Management
2. Expense Management
3. Income Management
4. Budget Management
5. Reports
6. Logout
============================================================
```

## Application Flow

```text
                    Login / Register
                           │
                           ▼
                       Dashboard
                           │
          ┌────────────────┼────────────────┐
          │                │                │
          ▼                ▼                ▼
      Categories       Expenses          Income
          │                │                │
          └────────────────┼────────────────┘
                           │
                           ▼
                        Budgets
                           │
                           ▼
                        Reports
```

## Reports

The application provides three main reports.

### Financial Summary

Displays:

- Total income
- Total expenses
- Current balance

### Category Expense Report

Displays total spending for each expense category.

### Budget Report

Displays:

- Budget amount
- Amount spent
- Remaining budget

## Security

The project includes:

- Password hashing using bcrypt
- Database credentials stored using environment variables
- `.env` excluded from Git
- Parameterized SQL queries
- Input validation
- Database transaction rollback
- Database connection cleanup

## Error Handling

The application handles common errors using:

- Input validation
- Database exception handling
- Transaction rollback
- Connection cleanup
- User-friendly error messages

## Screenshots

### Login

![Login](screenshots/login.png)

### Dashboard

![Dashboard](screenshots/dashboard.png)

### Expense Management

![Expense Management](screenshots/expenses.png)

### Budget Management

![Budget Management](screenshots/budgets.png)

### Financial Reports

![Financial Reports](screenshots/reports.png)

## Future Improvements

Possible future enhancements include:

- Expense editing
- Income editing
- Advanced monthly analytics
- Data visualization
- CSV/PDF report export
- Recurring expenses
- Expense search and filtering
- Improved dashboard analytics
- Web-based interface
- REST API

## Author

**Melita Agnes Dsouza**

Computer Science & Engineering Student

## License

This project is developed for educational and portfolio purposes.