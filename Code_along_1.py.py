"""
Jesse's code
I will be practicing how to use formstting strings using an ID Badge Program
"""
print("Please enter the following informstion: ")
print()
first = input("First_name: ")
last = input("Last_name: ")
email = input("Email_Address: ")
phone= input("Phone_Number: ")
job_title = input("Job Title: ")
id_number = input("ID Number: ")

print("\nThe ID card is: ")
print("----------------------------------------")
print(f"{last.upper() } , {first.capitalize() }")
print(job_title.title())
print(f"ID: {id_number}")
print()
print(email.lower())
print(phone)
print("-----------------------------------------")