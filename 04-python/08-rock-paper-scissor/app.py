import random
def play():
    while True:
        player = input("Enter your choise: s, r, p: ")
        computer = random.choice(['s', 'r', 'p'])
        print(f'Player Choise is {player} vs Computer choise is {computer}.')
        if player == computer:
            print('Tie')
            break
        # Game Rule: s > p, r > s, p > r
        if player != computer:
            if (player == 's' and computer == 'p') or\
            (player == 'r' and computer == 's') or\
            (player == 'p' and computer == 'r'):
                print('Player is win!!!')
                break
            else:
                print('Computer is win!!!')
play()

## The big topic that I need to understand is what is the different between

# break
# Print
# return while using function.