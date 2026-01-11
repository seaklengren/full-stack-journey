foods = []
prices = []
total = 0

while True:
    food = input("Enter your food or press (q) to quick: ").lower()
    if food == 'q':
        break 
    else:
        price = float(input(f"Enter the price ($): "))
        foods.append(food)
        prices.append(price)
print("-----Your Card list is-----:")
for food,price in zip(foods,prices):
    print(food, price)
    total += price # total = total + price, this increment price ever loop is running.
print(f'The total shopping is: {total}')

    