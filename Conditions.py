# temperature = float(input("What is your temperature  in degrees Celcius? "))
# if temperature > 40.5:
#     print("Go to to the hospital!")
# elif temperature > 39.4:
#     print("Call your doctor!")
# else:
#     print("Consider having some rest or medicine")

num_1 = int(input("What is the first number? "))
num_2 = int(input("What is the second number? "))

if num_1 > num_2:
    print("The first number is greater")
if num_1 != num_2:
    print("The numbers are not equal")
else:
    print("The second number is not graeter")
if num_2 > num_1:
    print("The second number is greater")
else:
    print("The second number is not greater")

print() 
animal = input("What is your favorite animal? ")
if animal.lower() == "bear":
    print("That is my favorite")
else:
    print("That is not my favorite.")