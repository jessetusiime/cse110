"""
Author: TUSIIME JESSE
Description: Grade Calculator Program
"""

grade = float(input("Enter your grade: "))
letter_grade = ""

if grade >= 90: 
    letter_grade = "A"
elif grade >= 80:
    letter_grade = "B"
elif grade >=70:
    letter_grade = "C"
elif grade >= 60:
    letter_grade = "D"
else:
    letter_grade = "F"

    
if grade >= 70:
    print("You passed the course!")
else:
    print("You failed the course!")

# Add plus and minus signs
last_digit = int(grade % 10)

if grade < 90 and grade > 60 and last_digit >= 7:
    letter_grade = letter_grade + "+"
elif grade < 90 and grade > 60 and last_digit < 3:
    letter_grade = letter_grade + "-"

print(f"Your grade is {letter_grade}")


