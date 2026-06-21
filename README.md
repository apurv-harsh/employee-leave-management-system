# Employee Leave Management System

A menu-driven Employee Leave Management System developed using **Python 3.13**, **Object-Oriented Programming (OOP)**, and **SQLite**. The application supports employee management, leave request processing, approval workflows, reporting, and persistent database storage through a command-line interface (CLI).

## Project Highlights

- Developed using Python 3.13 and SQLite
- Implemented Employee and Leave CRUD operations
- Designed leave approval workflow (Pending, Approved, Rejected, Cancelled)
- Applied Object-Oriented Programming (OOP) principles
- Integrated SQLite for persistent data storage
- Generated employee leave reports
- Implemented input validation and business rules

---

## Features

### Employee Management

- Add Employee
- View Employee
- Edit Employee
- Delete Employee

### Leave Management

- Apply Leave
- View Leave Requests
- Edit Leave Requests
- Cancel Leave Requests
- Approve Leave Requests
- Reject Leave Requests

### Reports

- View All Employee Leave Reports
- View Individual Employee Leave Report

### Leave Workflow

Pending → Approved
Pending → Rejected
Pending → Cancelled

---

## Technologies Used

- Python 3.13
- SQLite3
- Object-Oriented Programming (OOP)
- Command Line Interface (CLI)

---

## Project Structure

```text
employee-leave-management-system/
│
├── README.md
├── main.py
├── menu.py
├── employee_manager.py
├── leave_manager.py
├── database.py
├── requirements.txt
├── .gitignore
│
└── screenshots/
    ├── main-menu.png
    ├── add-employee.png
    ├── apply-leave.png
    ├── approve-leave.png
    └── reports.png
```
---

## Database Design

### Employees Table

| Column | Description     |
| ------ | --------------- |
| emp_id | Primary Key     |
| fname  | First Name      |
| lname  | Last Name       |
| dept   | Department      |
| salary | Employee Salary |

### Leaves Table

| Column     | Description      |
| ---------- | ---------------- |
| leave_id   | Primary Key      |
| emp_id     | Foreign Key      |
| start_date | Leave Start Date |
| end_date   | Leave End Date   |
| reason     | Leave Reason     |
| status     | Leave Status     |

---

## Object-Oriented Design

### Employee

Represents employee information such as:

- Employee ID
- Name
- Department
- Salary

### LeaveRequest

Represents leave request information such as:

- Leave ID
- Employee ID
- Leave Dates
- Leave Reason
- Leave Status

---

## How to Run

### Clone the Repository

```bash
git clone <repository-url>
cd employee-leave-management-system
```

### Create Database

```bash
python database.py
```

### Run Application

```bash
python main.py
```

---

## Screenshots

### Main Menu

![Main Menu](screenshots/main-menu.png)

### Add Employee

![Add Employee](screenshots/add-employee.png)

### Apply Leave

![Apply Leave](screenshots/apply-leave.png)

### Approve Leave

![Approve Leave](screenshots/approve-leave-rejectstatus.png)
![Approve Leave](screenshots/approve-leave-pendingstatus.png)

### Reports

![Reports](screenshots/reports.png)

### Reports

![Reports](screenshots/reports.png)

---

## Future Enhancements

- Employee Search and Filtering
- Leave Balance Tracking
- Role-Based Access Control
- REST API Integration
- Web Interface using Django

---

## Author

Developed as a portfolio project to demonstrate practical application of Python, OOP, SQLite, CRUD operations, and software design principles.
