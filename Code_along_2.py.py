"""
Author: Jesse Tusiime

Purpose: Area of shapes calculator
"""
import math
# Area of a square.
side = float(input("What is the of a side of the square? "))
square_area = side ** 2
print(f"The area of the square is {square_area}.")
print()

#  Area of a rectangle.
length = float(input("What is the length of the rectangle? "))
width = float(input("What is the width of the rectangle? "))
rect_area = length * width
print(f"The area of the rectangle is {rect_area}.")
print()

# Are of a circle.
radius = float(input("What is the radius of the circle? "))
circle_area = math.pi * radius ** 2
print(f"The area of the circle is {circle_area}.")

# Display the values in cm^2 and m^2

# Area of a square.
side = float(input("What is the of a side of the square? "))
square_area = side ** 2
print(f"The area of the square is {square_area} in cm^2.")
print(f"The area of the square is {square_area / 10000} in m^2.")
print()

#  Area of a rectangle in m^2.
length = float(input("What is the length of the rectangle in cm? "))
width = float(input("What is the width of the rectangle in cm? "))
rect_area = length * width
print(f"The area of the rectangle is {rect_area} in cm^2.")
print(f"The area of the rectangle is {rect_area / 10000} in m^2.")

# Area of a circle.
radius = float(input("What is the radius of the circle? "))
circle_area = math.pi * radius ** 2
print(f"The area of the circle is {circle_area:.2f} in cm^2.")
print(f"The area of the circle is {circle_area / 10000} in m^2.")