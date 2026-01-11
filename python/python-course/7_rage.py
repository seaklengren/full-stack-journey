### rang
## Difinition: Use to generate a sequence of integer.
## Syntax: range(start, stop, step)
for num in range(3):
    print(num) # an argument 3 is the stop as we give see only one argument.

for num in range(1,5):
    print(num) # 1 = Arg start, 5 = Arg Stop. Output of the rage is 1,2,3,4. num = 5 is exclusive

for num in range(1,10,2):
    print(num)
### rang() is require only one argument, all other arguement is optional. Without arguement output will be TypeError
for num in range():
    print(num)

for num in range(40,0,-10):
    print(num) #output 40,30 10
### create a list using list() list constructor and range()
my_list = list(range(1,10))
print(my_list)

###Key Summary
# range(): used to created the sequence of charater
# What is the only one argument that range() require? Ans: Stop
# What Error happend if range() has no argument? Ans: Error Type
# Syntax range(start, stop, step), start and step argument is optional.

