manu = {'pizza': 3.00,
        'nachos': 4.50,
        'popcor': 6.00,
        'fry': 2.50,
        'chips': 1.00,
        'pretzel': 3.50,
        'soda': 3.00,
        'lemonade': 4.25,
        }
carts = []
total = 0
print('--------Manu---------')
for key, value in manu.items():
    print(f'{key:9}: {value:.2f}$')
print('---------------------')
while True:
    food = input("Enter the food on the manu or press q to leave: ").lower()
    if food == 'q':
        break
    elif manu.get(food) is not None:
        carts.append(food)
for food in carts:
    total = total + manu.get(food)
    print(food, end=' ')
print(f'The total is {total}.')