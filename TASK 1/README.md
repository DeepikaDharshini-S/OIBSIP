
# BMI Calculator – Advanced GUI Application

## Internship Details
- Organization: Oasis Infobyte
- Program: AICTE OIB-SIP
- Domain: Python Programming
- Task: BMI Calculator
- Level: Advanced

## 1. Project Objective
# TASK 1 - Advanced BMI Calculator

A Python-based BMI Calculator with a graphical user interface,
SQLite database integration, BMI history tracking and data visualization.

## 2. Technologies Used
- Python
- Tkinter
- SQLite3
- Matplotlib
- VS Code

## 3. Features
- Graphical user interface
- Weight and height input
- Automatic BMI calculation
- BMI category classification
- Colour-coded results
- Input validation
- Multiple user support
- SQLite database storage
- Historical BMI records
- BMI trend visualization
- Database error handling

## 4. BMI Formula
BMI = Weight (kg) / Height (m)²

## 5. BMI Categories
- Underweight: Below 18.5
- Normal Weight: 18.5–24.9
- Overweight: 25–29.9
- Obese: 30 and above

## 6. Project Structure
TASK 1/
    bmi_calculator.py
    bmi_database.db
    README.md
    screenshots/

## 7. Installation
Install Python 3.

Create a virtual environment:

python -m venv venv

Activate it:

venv\Scripts\activate

Install dependencies:

pip install -r requirements.txt

## 8. Execution
Run:

python bmi_calculator.py

## 9. Database
SQLite stores:
- User name
- Weight
- Height
- BMI value
- BMI category
- Date and time

The database is created automatically.

## 10. Privacy
BMI records are stored locally in the SQLite database.
The application does not send user information to an
external server. Users should avoid sharing their
database file publicly because it may contain personal
measurements.

## 11. Author
Deepika Dharshini S

## 12. Conclusion
This project demonstrates Python GUI development,
database integration, input validation and data
visualization.
