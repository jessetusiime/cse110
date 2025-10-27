numbers = []
new_number = ""

print("Enter a list of numbers, type 0 when finished.")

while new_number != 0:
    new_number = int(input("Enter  number: "))
    if new_number != 0:
        numbers.append(new_number)

total = 0

for number in numbers:
    total += number
print(f"The sum is: {total}")

numbers_sum = len(numbers)

average = total / numbers_sum

print(f"The average is {average}")

largest = max(numbers)
print(f"The largest number is {largest}")

smallest = 9999999999

for number in numbers:
    if number > 0 and number < smallest:
        smallest = number
    
print(f"The smallest positive number is {smallest}")