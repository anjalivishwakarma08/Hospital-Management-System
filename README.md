# Hospital Management System

A Hospital Management System developed using Python, Tkinter, and MySQL.

## Features
- Add Patient Records
- Store Patient Information in MySQL Database
- GUI Interface using Tkinter
- Database Connectivity using MySQL Connector

## Technologies Used
- Python
- Tkinter
- MySQL
- mysql-connector-python

## Database

Create a database named:

hospital_db

Create table:

CREATE TABLE patients (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(100),
    age INT,
    disease VARCHAR(100)
);

## How to Run

1. Install dependencies

pip install mysql-connector-python

2. Configure MySQL credentials in db_connect.py

3. Run

python gui_add_patient.py

## Author

Anjali Vishwakarma