# Driving Licence Management System

A Python and MySQL-based Driving Licence Management System developed as a **Class 12 CBSE Informatics Practices project (Academic Session 2026–2027).**

## About the Project

This project demonstrates how Python can be connected with MySQL to create a simple database management application.

It provides a menu-driven interface to register new driving licence records, update existing records, delete records and display stored information.

This repository is primarily intended for **high school students who are learning Python, MySQL and database connectivity**.

## Features

- **Licence Registration:** Insert new driving licence records into the database.
- **Record Updation:** Update existing licence holder information.
- **Record Deletion:** Delete an existing record after confirmation.
- **Record Display:** View all the records stored in the database.
- **MySQL Connectivity:** Perform database operations using Python and PyMySQL.

## Technologies Used

- Python 3
- MySQL
- PyMySQL
- Visual Studio Code

## Database Setup

Before running the Python program, you need to create the required MySQL database.

### Step 1: Install the Requirements

Install Python and MySQL Server on your computer.

Install the PyMySQL library using:

```bash
pip install pymysql
```

### Step 2: Create the Database

Open MySQL and execute the following command:

```sql
CREATE DATABASE Driving_Licence_Database;
```

### Step 3: Select the Database

```sql
USE Driving_Licence_Database;
```

### Step 4: Create the Table

Create a table named `driving_licence` with the following structure:

```sql
CREATE TABLE driving_licence (
    dl_no VARCHAR(20) PRIMARY KEY,
    Name VARCHAR(50) NOT NULL,
    FName VARCHAR(50) NOT NULL,
    Address VARCHAR(100) NOT NULL,
    BG VARCHAR(5) NOT NULL,
    DOB DATE NOT NULL,
    Issue_date DATE,
    Valid_date DATE
);
```

### Step 5: Configure Database Connectivity

Open the Python source code and configure your MySQL connection details:

```python
con = pymysql.connect(
    host="localhost",
    user="root",
    password="YOUR_PASSWORD",
    database="Driving_Licence_Database"
)
```

Replace `YOUR_PASSWORD` with your own MySQL password.

### Step 6: Run the Project

Open the project folder in Visual Studio Code or Python IDLE and run the main Python file.

The menu will appear in the terminal, allowing you to perform the available operations.

## Learning Purpose

This repository is shared to help high school students:

- Understand Python–MySQL connectivity.
- Learn basic SQL commands.
- Understand CRUD operations (Create, Read, Update and Delete).
- Get ideas for their own Informatics Practices projects.
- Learn how a simple menu-driven database application works.

Students are welcome to explore the code, understand its logic and use the project as a learning reference.

## Important: Source Code Usage Policy

**Please read before using this repository.**

This is my original academic project, developed for my Class 12 board practical work.

Until my Class 12 board examinations are over, I kindly request everyone:

- Do not copy or reproduce the exact source code.
- Do not submit this project as your own academic work.
- You are welcome to read the code, understand the logic, learn the concepts and take inspiration for your own projects.

I intend to reconsider and update the code-sharing permissions after my board examinations are over.

Thank you for respecting my work and supporting learning through open knowledge!

## Author

**Shreyas Arun**

Class 12 | CBSE | Academic Session 2026–2027

## Disclaimer

This is an educational database management project. It is not an official driving licence issuing, verification or government-authorised application.
