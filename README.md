🐍 Scientific Computing with Python — FCC Projects

This repository contains solutions to 5 required projects from the Scientific Computing with Python Certification
 by freeCodeCamp.
Each project is implemented in a separate Python file and can be tested independently.

📦 Projects
#	Project Name	File	Description
1	🧮 Arithmetic Arranger	arithmetic_arranger.py	Formats and arranges arithmetic problems vertically and side-by-side.
2	💰 Budget App	budget_app.py	Budget class for tracking deposits, withdrawals, and generating spend charts.
3	📐 Polygon Area Calculator	polygon_area_calc.py	Object-oriented shape classes to calculate areas and visualize shapes.
4	🎲 Probability Calculator	probability_calculator.py	Uses probability and random experiments to estimate outcomes.
5	⏰ Time Calculator	time_calculator.py	Adds time durations and calculates resulting day and time.
🧰 Technologies Used

🐍 Python 3

📊 Built-in libraries: math, random, etc.

✅ Tested with the official freeCodeCamp Python Testing Suite

🚀 How to Run

Clone the repo

git clone https://github.com/YourUsername/scientific-computing-python-projects.git
cd scientific-computing-python-projects


Run any project file

python3 arithmetic_arranger.py


(Optional) Run tests with FCC Replit tester or your own unit tests.

🧪 Project Details
1. Arithmetic Arranger

Takes a list of arithmetic problems (addition/subtraction).

Formats them vertically for display.

Optional solution display.

2. Budget App

Category class with deposit, withdraw, transfer methods.

Generates text-based spend chart.

3. Polygon Area Calculator

Rectangle and Square classes.

Supports area, perimeter, diagonal, and ASCII representation.

4. Probability Calculator

Hat class to store colored balls.

Runs experiments to estimate probabilities.

5. Time Calculator

Adds start time and duration.

Handles AM/PM, next day(s), and optional starting weekday.

🏁 Example Usage
from arithmetic_arranger import arithmetic_arranger

print(arithmetic_arranger(["32 + 698", "3801 - 2", "45 + 43", "123 + 49"], True))

from budget_app import Category

food = Category("Food")
food.deposit(1000, "initial deposit")
food.withdraw(150.25, "groceries")
food.withdraw(200, "restaurant")
print(food)

📜 License

This project is part of the freeCodeCamp curriculum.
Feel free to use or modify the code for learning purposes.

👤 Author

BondAlex-maker
🔗 GitHub Profile
