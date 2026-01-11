# Note 1KG = 2.2046 Pounds
weigh = float(input("Enter your weight: "))
unit_type = input("Is your weight is the Kg or Pounds? (K or L)?: ").lower().strip()
if unit_type == 'k':
    result = weigh * 2.2046
    unit = 'Kg'
elif unit_type == 'l':
    result = weigh/2.2046
    unit = 'Pound'
else:
    print(f'Your {unit_type} is not a correct unit type.')

print(f'Your current weight is: {round(result, 2)} {unit}.')