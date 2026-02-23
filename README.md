# Objective
The objective of this task is to use SQL inside Python to extract basic sales information such as:
Total quantity sold
Total revenue generated
The results are displayed using print statements and a simple bar chart.
# Tools & Technologies Used
Python
SQLite (built-in with Python)
sqlite3
pandas
matplotlib
# Project Structure
ELEVATE LABS TASK_7/
│
├── main.py
├── sales_data.db
├── sales_chart.png
└── README.md
# Database Details
A small SQLite database named sales_data.db was created.
Table: sales
Column	Data Type
product	TEXT
quantity	INTEGER
price	REAL
Sample data was inserted manually inside the Python script
# How to Run the Project
Install required libraries: pip install pandas matplotlib
Run the script: python task7.py
View:
Printed summary in terminal
Generated bar chart
Saved image file
# Learning Outcomes
Connected Python to a SQLite database
Executed SQL queries inside Python
Used GROUP BY and aggregate functions
Loaded SQL results into pandas
Created data visualization using matplotlib