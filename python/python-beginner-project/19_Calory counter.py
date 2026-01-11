foods = {'rice': 50, 'pizza': 10, 'milk':20}

total_calory = 0

while True:
    print("_________________________________________________")
    print("Food Manu: Rice, Pizza, Milk")
    user = input("Enter your food any food in the manu or press E to Exit: ").lower()
    if user == 'rice':
        total_calory += foods['rice']
        print(f"Your Current Intake is {total_calory} calory.")
        continue
        
    elif user == 'pizza':
        total_calory += foods['pizza']
        print(f"Your Current Intake is {total_calory}")
        continue
        

    elif user == 'milk':
        total_calory += foods['milk']
        print(f"Your Current Intake is {total_calory}")
        continue

    elif user == 'e':
        break
    else:
        print("Please Enter again!!!!")
        