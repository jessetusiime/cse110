"""
Author: Jesse Tusiime
Purpose: Calculator Program
"""
age = int(input("How old are you? "))
next_age = age + 1
print(f"On your next bithday, you will be {next_age}")
print() 

egg_cartons = int(input("How many egg cartons do you have? "))
egg_num = 12 * egg_cartons
print(f"You have {egg_num} eggs")
print()

cookies = int(input("How many cookies do you have? "))
people = int(input("How many people are there? "))
each = cookies / people
print(f"Each person may have {each:.2f} cookies")