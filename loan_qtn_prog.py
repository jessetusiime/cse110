"""
Author: TUSIIME JESSE
Description: The program will determine whether the user qualifies for a loan
"""

print("Provide a rating on scale of 1-10")
print()
loan_amount = int(input("How large is the loan? "))
credit_hist = int(input("How good is your credit history? "))
income = int(input("How high is your income? "))
dwn_pymt = int(input("How muchis your down payment? "))

give_loan = False

if loan_amount >= 5:
    if credit_hist >= 7 and income >= 7:
        give_loan = True
    elif credit_hist >=7 or income >= 7:
        if dwn_pymt >= 5:
            give_loan = True
        else:
            give_loan = False
    else:
        if credit_hist < 4:
            give_loan = False
            if income >= 7 and dwn_pymt >= 7:
                give_loan = True
            elif income >=4 and dwn_pymt >= 4:
                give_loan = True
            else: give_loan = False 
if give_loan:
    print("Congragulations! You qualify for the loan")
else:
    print("Sorry! You don't qualify for the loan")