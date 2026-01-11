# A = P(1 + r)^t
principle = 0
rate = 0
time = 0
while True: 
    principle = float(input("Enter your principle: "))
    rate = float(input("Enter your rate: "))/100
    time = int(input("Enter the time: "))
    if principle <= 0 or rate <= 0 or time <= 0:
        print('Principle, rate and time must > 0')
        break
    else:
        total = round(principle*(1 + rate)**time,2)
        print(total)
        break
