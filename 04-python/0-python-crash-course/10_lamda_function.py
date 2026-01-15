### Lamda function and how it work?
# Example of Function
def square(num):
    return num ** 2
square(9)

# But when we come to working with high order function like ma() and filter(), 
# In those cases, we can use inline function.
lambda num: num ** 2
# As mention elier, lambda() is anonymous.
numbers = [1, 2, 3, ,4, 5]
even_numbers = list(filter(lambda x: x % 2 == 0, numbers))
print(even_numbers)
## lamp() best practise, it is not a good practise to assign a variable to lamda()
number = [1, 2, 3, 4, 5]
square = lambda x: x ** 2
squared_numbers = list(map(square, number))
## In this case, we should use reqular function
numbers = [1, 2, 3, 4, 5]
def square(num):
    return num ** 2
square_numbers = list(map(square, numbers))
print(square_numbers)
##