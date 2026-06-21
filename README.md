# Employee Leave Management System

A robust, terminal-based database application built with Python and SQLite3 designed to manage corporate employee records and process leave requests securely. This project demonstrates high-utility software engineering principles, including defensive input validation, transaction lifecycle management, and relational database normalization.

## Key Engineering & Architecture Highlights

-   **Defensive Input Design:** Leveraged raw string captures as "gatekeepers" to gracefully catch blank inputs (allowing users to cancel actions by hitting Enter) before initiating data-type conversions, completely neutralizing unhandled `ValueError` or `TypeError` system crashes.
-   **Relational Integrity (SQLite-Normalized):** Designed a secure database schema utilizing primary keys, auto-increment fields, and foreign keys (`PRAGMA foreign_keys = ON;`) to link independent `employees` and `leaves` datasets.
-   **State-Driven Transaction Management:** Implemented safe `sqlite3` execution chains by placing explicit `conn.commit()` markers immediately following validated database operations to protect data against concurrent locking conflicts (`OperationalError: database is locked`).
-   **Chronological Date Ordering Logic:** Utilized Python’s `datetime` object parsing to strictly enforce `YYYY-MM-DD` standard ISO formatting, preventing text-sorting anomalies and blocking chronologically invalid date sequences (e.g., end dates preceding start dates).
-   **Relational Data Aggregation:** Deployed multi-table `INNER JOIN` queries to dynamically assemble real-time reports merging numeric foreign keys with descriptive string data fields (such as employee first and last names).

---

## System Features & Workflows

### Employee Management

- Add new employee profiles to the secure local index.
- Update employee profiles (Department / Salary fields) safely utilizing SQLite Type Affinity conversions.
- Delete employee records with built-in "Are you sure?" confirmation guard rails.

### Leave Management

- Apply for employee leaves with precise automated time-duration calculation (`(end_date - start_date).days + 1`).
- Isolate data input loops (modifying a broken date field does not erase or force a re-entry of previous parameters).
- Modify, Approve, or Reject pending leave entries.
- Cancel active leave workflows with dynamic `target_status` variable parameters.

### Reports

- View all submitted employee leaves inside structured tables.
- Filter comprehensive leave balances or history tracking bound strictly to an isolated Employee ID foreign key utilizing `cursor.fetchall().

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
