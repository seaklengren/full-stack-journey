# 25/12/2025 
# The aim of this project is to ask a computer to guess the number from the user.
import random
def computer_number(x):
    low = 1
    high = x
    feedback = ''
    while feedback != 'c':
        guess = 3 #random.randint(low, high)
        feedback = input(f'If {guess} is too high(H), too low(L) or correct(C)\n: ').lower()
        if feedback == 'l':
            low = guess + 1
        elif feedback == 'h':
            high = guess - 1
    print("correct")

computer_number(10)


