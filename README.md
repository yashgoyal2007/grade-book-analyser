# 🧮 Gradebook Analyzer

> A simple Python project that helps teachers and students record, analyze, and view their class grades — all from the terminal.

---

## 🌟 Overview

The Gradebook Analyzer is a beginner-friendly Python program that:
- Accepts student names and marks  
- Calculates average, median, highest, and lowest scores  
- Assigns letter grades (A–F)  
- Shows pass/fail statistics  
- Displays everything in a clean formatted table  
- Lets users re-run the analysis easily

This project combines Python fundamentals like functions, loops, dictionaries, and list comprehensions — making it a great hands-on learning exercise.

---

## ⚙ How It Works

When you run the program, it:
1. Welcomes the user and shows a simple menu.  
2. Lets you enter student names and marks.  
3. Calculates all key statistics.  
4. Assigns grades automatically.  
5. Prints an organized results table.  
6. Gives you an option to re-run or exit.

---

## 🧱 Features by Task

### 🧩 Task 1: Project Setup
- Created main file gradebook.py
- Added project header (name, date, title)
- Displayed welcome message and menu options

### 🧍‍♂ Task 2: Data Entry
- User enters student count, names, and marks  
- Stored in a dictionary:
  ```python
  marks = {"Alice": 78, "Bob": 92, "Carol": 56}
📊 Task 3: Statistical Analysis
Functions to compute:

Average

Median

Highest and lowest marks

🎯 Task 4: Grade Assignment
Grade rules:

Grade	Range
A	90+
B	80–89
C	70–79
D	60–69
F	<60

Stored in new dictionary:

python
Copy code
grades = {"Alice": "C", "Bob": "A", "Carol": "D"}
Printed grade distribution summary.

🧠 Task 5: Pass/Fail Filter
Used list comprehension:

python
Copy code
passed_students = [n for n, m in marks.items() if m >= 40]
failed_students = [n for n, m in marks.items() if m < 40]
Displayed both lists and counts.

🪶 Task 6: Results Table + Loop
Prints formatted table:

markdown
Copy code
Name        Marks     Grade
----------------------------
Alice       78        C
Bob         92        A
Carol       56        D
----------------------------
Added a looped menu to re-run or exit.

🧰 Technologies Used
Python 3.x

Built-in data structures (dict, list)

Functions, loops, if-elif-else, list comprehensions

No external libraries — 100% beginner-friendly!

🧑‍💻 How to Run
Clone or create the folder:

bash
Copy code
mkdir gradebook_analyzer
cd gradebook_analyzer
Save your Python script as gradebook.py.

Run the program:

bash
Copy code
python gradebook.py
Follow on-screen steps to enter student data.

💡 Example Output
markdown
Copy code
========== Gradebook Analyzer ==========
1. Enter Student Data and Analyze
2. Exit
Enter your choice (1/2): 1
Enter how many students: 3

Enter student name: Yash
Enter student marks: 88
Enter student name: Rahul
Enter student marks: 99
Enter student name: Komal
Enter student marks: 77

------ Grade Statistics ------
Average Marks: 88.00
Median Marks: 88.00
Highest Score: Rahul with 99
Lowest Score: Komal with 77
------------------------------

------ Grade Distribution ------
Grade A: 1 student(s)
Grade B: 1 student(s)
Grade C: 1 student(s)
--------------------------------

------ Pass/Fail Summary ------
Passed Students (3): ['Yash', 'Rahul', 'Komal']
Failed Students (0): []
--------------------------------

------ Final Results ------
Name         Marks     Grade
----------------------------
Yash       88        B
Rahul        99        A
Komal        77        C
----------------------------
🧾 Project Summary
Feature	Description
📘 Input	Manual entry of student names and marks
🧮 Stats	Calculates average, median, max, min
🎓 Grades	Assigns grades (A–F)
✅ Filters	Lists passed & failed students
🧾 Output	Formatted results table
🔁 Loop	Allows re-run or exit

✨ Author
Yash Goyal
📅 Created: November 2025
📘 Project: Gradebook Analyzer
