# Date 25/12/2025
# Project Description: In this project, the company will generate random number
# and we will guest that number.
import random
def guess(x):
    computer_number = random.randint(1,x)
    player_guess = 0
    while player_guess != computer_number:
        player_guess = int(input("Enter your number: "))
        if player_guess < computer_number:
            print("Your number is lower computer number.")
        else: 
            print("Your number is greater than computer game.")
    return "Congratualation!!!"   
guess(10)

# What problem do I face when creating this project?
# One of the main problem that I come accross during working on this project is
# I assign this variable"player_guess = int(input("Enter your number: "))" outside the while loop.
# That cause an weird output as the loop is running the same play_numer
# the it will become an indifinit loop.
# To rectiy this, I need to rewatch the lecture and I found that
# We first, need to initailise the variable player_guess outside the loop and
# reassign the variable again in side the loop
# The reason that we need to assing the playter_guest outside the loop first,
# This allows programing to reconise that variable and we can make a comparision.