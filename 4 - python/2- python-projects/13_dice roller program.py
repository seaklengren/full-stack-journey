import random

# print('\u25CF \u250C \u2500 \u2510 \u2502 \u2514 \u2518')
# The above print statment is to create a symbol for the dices
# Unicode output: ● ┌ ─ ┐ │ └ ┘

# "┌─────────┐"
# "│         │"
# "│         │"
# "│         │"
# "└─────────┘"

dices_art = {
    1: ("┌─────────┐", 
        "│         │", 
        "│    ●    │", 
        "│         │", 
        "└─────────┘"),
    2: ("┌─────────┐", 
        "│  ●      │", 
        "│         │", 
        "│       ● │", 
        "└─────────┘"),
    3: ("┌─────────┐", 
        "│  ●      │", 
        "│     ●   │", 
        "│       ● │", 
        "└─────────┘"),
    4: ("┌─────────┐", 
        "│  ●    ● │", 
        "│         │", 
        "│  ●    ● │", 
        "└─────────┘"),
    5: ("┌─────────┐", 
        "│ ●     ● │", 
        "│    ●    │", 
        "│ ●     ● │", 
        "└─────────┘"),
    6: ("┌─────────┐", 
        "│ ●     ● │", 
        "│ ●     ● │", 
        "│ ●     ● │", 
        "└─────────┘")
}

dice = []
total = 0
num_of_dice = int(input("How many dice?: "))

for dic in range(num_of_dice):
    dice.append(random.randint(1, 6))
print(dice)

## Display the dices as vertial line
# for dic in range(num_of_dice):
#     for line in dices_art.get(dice[dic]):
#         print(line)

## Display the dice as horizontal line
for line in range(5):
    for dic in dice:
        print(dices_art.get(dic)[line],end='')
    print()

for dic in dice:
    total += dic
print(f'total: {total}')