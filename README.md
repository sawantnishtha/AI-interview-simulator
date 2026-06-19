# AI Interview Simulator: A Smart Python-Based Interview Practice System

## Aim

To create a Python-based interview simulator that helps students practice interview questions and receive basic feedback based on their answers.

## Project Description

AI Interview Simulator is a beginner-friendly Python mini project. It simulates a simple interview process for students and beginners. The program asks MCQ interview questions, accepts option A, B, C, or D, checks the selected option, gives marks, calculates the total score, percentage, performance level, feedback, and suggested improvement area, then generates a final feedback report.

The project also includes a simple Resume PDF Analyzer. The user can upload a resume PDF through the website, and the program reads the PDF text, checks important skill keywords using basic keyword matching, and suggests suitable job roles.

No advanced AI or machine learning is used.

## Main Features

- Welcome screen
- Main menu
- Candidate name input
- Interview category selection
- Java, Python, Web Developer, SDE, Machine Learning, Artificial Intelligence, and Aptitude categories
- 14 questions per interview
- 12 MCQ interview questions
- 2 machine coding / DSA logic questions
- A, B, C, D option selection
- Correct answer checking
- Score for each answer
- Final score display
- Percentage display
- Performance level display
- Suggested improvement area
- Feedback report
- Text file report saving
- Resume PDF Analyzer with file upload
- Skills found and missing skills display
- Resume score out of 100
- Resume improvement suggestions
- Previous report viewing

## Python Concepts Used

- Variables
- Input and output
- Lists
- Dictionaries
- Functions
- Loops
- If-else conditions
- String methods
- File handling
- Exception handling
- Basic scoring logic
- Basic keyword matching

## How to Run Console Version

```bash
python ai_interview_simulator.py
```

## How to Run Website Version

Install Flask if it is not already installed:

```bash
pip install -r requirements.txt
```

Start the Flask website:

```bash
python app.py
```

Open this address in a browser:

```text
http://127.0.0.1:5000
```

## Website Dashboard

The Flask website includes:

1. Start Interview Simulator
2. Resume PDF Analyzer
3. View Previous Reports
4. Exit / Logout

## Example Flow

```text
Welcome to AI Interview Simulator

Main Menu
1. Start Interview Simulator
2. Resume Analyzer
3. View Previous Reports
4. Exit

Enter your choice: 1

Enter your name: Vaishnavi

Choose interview category:
1. Java
2. Python
3. Web Developer
4. SDE
5. Machine Learning
6. Artificial Intelligence
7. Aptitude

Enter choice: 2

Q1. What type of language is Python?
A. Compiled only
B. Interpreted high-level language
C. Assembly language
D. Markup language

Enter your answer: B
Correct Answer!
Score: 1/1

Final Score: 14/14
Percentage: 100.00%
Performance Level: Excellent
Feedback: Excellent performance! You have strong interview preparation.
Suggested Improvement Area: Practice advanced coding logic and explain answers with examples.

Report saved successfully.
```

## Scoring Logic

Each interview category contains 14 questions.

- 12 MCQ interview questions
- 2 machine coding / DSA logic questions
- 1 mark: correct option selected
- 0 marks: wrong option selected

## Feedback Logic

- 80% or above: Excellent
- 50% to 79%: Good
- Below 50%: Needs Improvement

## Resume Analyzer

The Resume PDF Analyzer uses simple keyword matching. The user uploads a proper PDF resume, and the program scans the extracted text for keywords such as:

- Python
- Java
- HTML
- CSS
- JavaScript
- SQL
- Flask
- Django
- React
- Data Structures
- Algorithms
- Communication
- Leadership
- Problem Solving
- Machine Learning
- Artificial Intelligence
- Data Analysis

Based on the keywords found, the program suggests job roles such as:

- Java Developer
- Python Developer
- Web Developer
- SDE
- Machine Learning Intern
- AI Intern
- Data Analyst

The output shows:

- Uploaded file name
- Skills found
- Missing important skills
- Suitable job roles
- Resume score out of 100
- Improvement suggestions

The resume analysis report is saved as a text file and can be opened from View Previous Reports.

## Updated Main Menu

```text
1. Start Interview Simulator
2. Resume Analyzer
3. View Previous Reports
4. Exit
```

## Visual Design Prompt

Design a simple and clean visual interface for a Python mini project called "AI Interview Simulator".

The interface should look student-friendly and professional. Use a light background with blue and white colors. The screen should show:

1. Project title at the top: AI Interview Simulator
2. A welcome section
3. Input box for candidate name
4. Category selection buttons:
   - Java
   - Python
   - Web Developer
   - SDE
   - Machine Learning
   - Artificial Intelligence
   - Aptitude
5. Question display area
6. A, B, C, D answer options
7. Submit Answer button
8. Score and percentage display area
9. Final feedback and improvement section
10. Save Report button

The design should look modern but simple, suitable for a beginner Python project. It should not look too advanced or complicated. The layout should be clear, readable, and good for classroom presentation.
