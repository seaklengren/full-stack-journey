# Banking Program
# Objective: the aim of this program allow user to 
# show_balance
# deposit the money
# withraw the money

## Process:
# 1. Lay out the tamplet, define 3 function, show_balance, deposit, withdraw
# 2. Print out the show_balance, deposit the money and withdraw the money so that the user can accept any option.
# 3. Use loop to interate the process untile user want to exit the program.
# 4. assign the loop in the main()

#. 1 lay out the tamplet

def show_balance(balance):
    print(f'Your Current Balance is {balance:.2f}$')
def deposit():
    amount = float(input("Amount to be deposited: "))
    if amount < 0:
        print("Your deposit amount must be greater than 0")
        return 0 
    else:
        return amount
def withdraw():
    amount = float(input("Enter the amount to be withdraw: "))
    if amount > balance:
        print(f'Insuffieient Funds')
        return 0
    elif amount <= balance:
        return amount
    else:
        print('Invalid Input')
        return 0
def exit():
    is_running = False
    return is_running
    
#. 2 print the welcome and show option so that the user can accept the option.

balance = 0
is_running = True
print("__________Welcome to Coding Bank___________")
while is_running: 
    user = input("Select one of the following option: ")
    if user == '1':
        show_balance(balance)
    elif user == '2':
        balance += deposit()
        print(f'Your Current Balance is {balance:.2f}$')
    elif user == '3':
        balance -= withdraw()
        print(f'Your Current Balance is {balance:.2f}$')
    elif user == '4':
        exit()
    else:
        print("The input is not valid")



