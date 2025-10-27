# def get_postive_value(prompt_text):
#     """
#     Prompt the user for a value then re-prompt them if it is negative
#     """
#     value = float(input(prompt_text))

#     while value < 0:
#         print("Sorry the value cannot be neagative!")

#         value = float(input(prompt_text))

#         return value

# length = get_postive_value("What is the length of the rectangle? ")
# width = get_postive_value("What is the width of the rectangle? ")

# area = length * width

# print(f"The area is {area}")

# def display_regular(message):
#     print(message)

# def display_uppercase(message):
#     new_message = message.upper()
#     print(new_message)

# def display_lowercase(message):
#     new_message = message.lower()
#     print(new_message)
    
# user_message = input("What is your message? ")

# display_regular(user_message)
# display_uppercase(user_message)
# display_lowercase(user_message)

import math
def compute_area_square(side):
    return side * side

def compute_area_rectangle(length, width):
    return length * width

def compute_area_circle(radius):
    return math.pi * radius * radius

shape = ""

while shape != "quit":
    shape = input("What is your shape? ")
    shape = shape.lower()

    if shape == "square":
        side = float(input("What is the side of your square? "))
        area = compute_area_square(side)
        print(f"The area of the square is {area:.2f}")

    elif shape == "rectangle":
        length = float(input("What is the length of the rectangle? "))
        width = float("What is the width of the rectangle? ")
        area = compute_area_rectangle(length, width)
        print(f"The area of the rectangle is {area}")

    elif shape == "circle":
        radius = float(input("What is the radius of the circle? "))
        area = compute_area_circle(radius)
        print(f"The area of the circle is {area}")

    else:
        print("Unknown shape! Type square, rectangle or circle")


# def num_check(num):
#     if num % 2 == 0:
#         print("even")
#     else:
#         print("odd")

# num_check(4)
    