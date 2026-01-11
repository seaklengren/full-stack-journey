### Loops
## Definition: Use to reapeat a block of code for a set number of time.
programming_languages = ['Rust', 'Java', 'Python', 'C++']
for languages in programming_languages:
    print(languages) # print is indented inside the loops otherwise the output is indentationError

## For loop to iterate in the string
for letter in "apple":
    print(letter)
## Nested loop using for loop
categories = ['Fruit', 'Vegetable']
foods = ['Apple', 'Carrot', 'Banana']
for category in categories:
    for food in foods:
        print(category,foods)
## While loop repeat a block of code until the condition is Fales
secret_number = 3
guess = 0

while guess != secret_number:
    guess = int(input('Guess the number (1-5): '))
    if guess != secret_number:
        print('Wrong! Try again.')

print('You got it!')

### break: is a statment to execution in python in loop
student_name = ['a', 'b', 'c']
for name in student_name:
    if name == 'b':
        break
    print(name) # at the time the loop reach b, it is break and the output is a

### continue
student_name = ['a', 'b', 'c']
for name in student_name:
    if name == 'b':
        continue
    print(name) # in this code, when name is equla to b it skip b and keep go ing.

### Mini Project: Create Guesting Password
