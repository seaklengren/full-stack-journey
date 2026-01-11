import time
my_time = int(input("Enter the time in second: "))

for x in range(my_time, 0, -1): # otherwise use reverse((0, my_time))
    seconds = x % 60
    minutes = int(x / 60) % 60
    hours = int(x/3600)
    print(f'{hours:02}:{minutes:02}:{seconds:02}')
    time.sleep(1) # this argument 1 speficy in the slee function, tell use 1 second differnt. if 2 then 2 second.
print("Time Up")

