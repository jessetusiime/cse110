# colors = ["red", "blue", "green", "yellow"]
# for color in colors:
#     print(color)

# for number in range(1, 9):
#     print(number)

# for i in range(2, 21, 2):
#     print(i)

# scripture = "rejoice evermore"

# for letter in scripture:
#     print(letter)


# word = "book"
# number_of_letters = 4

# for index in range(number_of_letters):
#     letter = word[index]
#     print(f"Index: {index} Letter: {letter}")

# Activity 3 WO4

word = "Commitment"

fav_letter = input("What is your favorite letter? ")

for letter in word:
    if letter.lower() == fav_letter.lower():
        print(letter.upper(), end="")
    else :
        print(letter.lower(), end="")

for letter in word:
    if letter.lower() == fav_letter.lower():
        print("_", end="")
    else:
        print(letter.lower(), end="")

