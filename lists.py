# friends = []
# new_friend = ""

# while new_friend != "end":
#     new_friend = input("Enter the name of a friend: ")
#     if new_friend != "end":
#         friends.append(new_friend)

# print("Your friends are: ")
# for friend in friends:
#     print(f" {friend}")

# colors = ["red", "green", "blue", "white"]

# print(colors[2])

# for color in colors:
#     print(color)


# colors.insert(2, "orange")
# for i in range(len(colors)):
#     color = colors[i]
#     human_count = i + 1
#     print(f"{human_count}-{color}")

# books = ["hollow", "grit", "dance", "run"]

# number_of_books = len(books)

# for i in range (len(books)):
#     book = books[i]
#     print(book)


# items = []
# new_item = ""

# while new_item != "quit":
#     new_item = input("Please enter the items of the shopping list (type: quit to finish): ")
#     if new_item != "quit":
#         items.append(new_item)

# print("The shoping list is:")
# for item in items:
#     print(f"Item: {item}")

# print("The shopping list with indexes is:")
# for i in range(len(items)):
#     item = items[i]
#     print(f"{i}. {item}")

# index = int(input(f"Which items would you like to change? "))
# another_item = input("What is the new item? ")

# items[index] = another_item

# print("The shopping list with indexes is:")
# for i in range(len(items)):
#     item = items[i]
#     print(f"{i}. {item}")


points_scored = [24, 18, 31, 42, 28]

running_total = 0

for point in points_scored:
    running_total = running_total + point
print(f"The player scored {running_total} points.")
