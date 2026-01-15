# The aim of this project is user play a game with the computer
# how to unindent (shift + tab)
import random
options = ('rock', 'paper', 'scissors')

# Game Rule:
# Rock > Scissors, Paper > Rock, Scissors > Paper
while True:
    computer = random.choice(options)
    user = input("Choose one of that 3 options (Rock, Paper or Scissors): ").lower().strip()
    if user not in options:
        print(f"{user} is invalid character.")
        continue #The coninue key word will restart the loop if the user input something incorrect
    if user == computer:
        print("It is tie!!!")
        continue
    if user != computer:    
        if (user == 'rock' and computer == 'scissors') or (user == 'paper' and computer == 'rock') or (user == 'scissors' and computer == 'paper'):
            print(f'You Win! {user} > than {computer}!!!')
            break
        else:
            print(f'You lose! {user} < than {computer}!!!')
        
