# User guess a number from a radom number generate by PC
import random
low_num = 1
high_num = 10
computer_num = random.randint(low_num, high_num)
attemp = 3
while True:
    user_num = input("Ener the numer: ")
    # check if the user input somthing that is not a number
    if user_num.isdigit():
        user_num = int(user_num)
        if user_num < low_num or user_num > high_num:
            print(f"{user_num} is out of range.")
        elif user_num < computer_num:
            print(f'{user_num} is lower than computer number.')
        elif user_num > computer_num:
            print(f'{user_num} is greater than computer number.')
        else:
            print('Congratualation!!!')
            break
    else:
        print("Invalid Charactors.")
    # every time user enter the number the attemp will be decrease by 1. If the attemp is 0, the game is end.
    attemp -= 1
    print(f'Your remaining attemp is {attemp}.')
    if attemp == 0:
            print("You have no more attemp.")
            break

   
        




    

