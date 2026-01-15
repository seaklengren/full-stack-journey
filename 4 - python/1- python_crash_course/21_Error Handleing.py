### Title: Error Handling
## Date: 14/12/2025 @ 8:09pm 
## Understanding Error Handling

## Part I
# Q1. What are common error message in python? 
#--> The common error message in python are: SyntaxError, NameError, TypeError, IndexError and AttributeError

# Q2. Give an example of SyntaxError and explain that example.
#--> print("Hello"
    # This code raise an SyntaxError: unexpected EOF while parsing 
    # EOF while parsing means End of File while reading

# Q3. Give an example of NameError and Expain that Example.
#--> print(name)
    # NameError: name is not defined
    # This code is I am trying to print variable name 
    # But python cannot find it because I have not define that variable yet.

# Q4. Give an Example of TypeError and Explain that example 
#--> 5 + '5'
    # TypeError: unsupported operand type(s) for +: int + str
    # I try to add the int to the string but python cannot perate that operation
    # Hence, it causes the TypeError

# Q5. Give an example of indexError and explian that code.
#--> my_list = [1,2,3]
    # print(mylist[3])
    # IndexError: list out of range
    # I am trying to print an item in the list that has an index 3 or position 4
    # but in the list there is only index 2 so python display the IndexError message.

# Q6. Give an example of AttributeError and Examplat that example.
#--> num = 432
    # num.append(5)
    # AttributeError: 'int' object has no attribute 'append'
    # I am trying to add 5 in num variable but the num has no append()
    # Hence, python display an AttributeError when I am trying to use a method
    # or property that doesn't exist for that data type.

## PartII

# Q1. What are some good debugging Techniqus in Python?
#--> Good debugging Techniaue in python is print() and f-string,Interative Debugging with the pbd Module 
# with.set().trace():, whais command and IDE Debugging Tools with function such as 
# breakingpoint, step execution and variable inspection. 
# As I am using VS Code so that I can also use VS Code Debugger.

# Q2. Give an Example of print() and f-string, and explain why it is usualful to debugg the code.
#--> Example
def divide_example(a, b):
    result = a/b
    print(f'{a} plus {b} so that the result is {result}')
    return result
divide_example(4,2)
# print() and f-string is usuaful because I can expect the variable and
# it helps me understand the flow.

# Q3. Give an example of interactive Debugging function and expalian the logic.
# Example
import pdb
def divide(a, b):
    pdb.set_trace()
    return a /b 
print(divide(10,2))
# break @ 9:06PM, return 9: 17PM
# pdb.set_trace() allow me to have an interative session with the code.
# But I need to understand the command ex n next line.
# This way I can inspect the variabl or create a breakpoint
# and allow to me to debuggin more effectively.

# Q4. Expalain the command whatis and continue in the pdb module.
# In pdb module, after running set_tract(), there is an interactive session.
# whatis command is to check the varaible or function.
# continue command when we want to continue the code.

# Q5. List 3 advantages of using IDEs for debugging purposes.
#--> 3 advantages of unsing IDEs for debugging purposes is breakpoints, step execution and variable inspection.

def divide(a, b):
    result = a / b
    return result

print(divide(10, 2))
print(divide(15, 3))

# To create a breakpoint, fist look at the line numer and the left margin on the numer
# Allow me to click on it and create a breakpoint. 
# After  it turn in red the breakpoint is created.

### Part III
# Date: 12/15/2025 @ 6:00PM
# Q1. How does the Exception Handling Work?
#--> Exception Hadling is a process o catching and managing errors that occure during the execution of the program.
    # I can predict any possible error and prevent any code break.
    # import key words are "try", "except", "else", "finally"
    # These important keyword create the block to handling error.

# Q2. Give an example using keywords 'try' and 'except' and explain the logic.
#--> Example
try:
    x = 10/0
    print(x)
except ZeroDivisionError:
    print("You cannot divide by zero")
# try: is a key worked to created a an block of code that the error might happend.
# except: this block is run if an error of the specified type is raised inside the try

# Q3. Give an example of all keywords try, except, else and finally.
try:
    x = 10/0
except ZeroDivisionError:
    print("You cann't divide by zero!")
else:
    print('Division Sucuessful:', x)
finally:
    print("This block always run. ")
# else: run is if no expection is raise in the try block.
# finally: run no matter what-wether or not an exception occcured. usuaful for clean up the task like closing the file.

# Date: 16/12/2025 @ 8:40PM
# Q4. Can you catch multiple exceptions with separate 'exception' blocks. If yes, please give an example and expalain your logic.
#--> Yer, I can. Please see my example below:
try:
    number = int('abc')
    result = 10/number
except ValueError:
    print("That was not a valid number.")
except ZeroDivisionError:
    print("You cannot divide by zero.")
    # Firstly, I use 'try' to create a block of code that I think that it is error.
    # int is an integer, so it cannot cast 'abc' to integer.
    # Also, the real number cannot divide by zero.
    # These code indicates that we can use more than one 'except' keyword to chatch 
    # an expected error that can break the code.

# Q5. Give an example of acessing the acual error message or object for logging or debugging.
##--> Example 
try:
    x = 1/0
except ZeroDivisionError as e:
    print(f"You cannot {e}")
# 'try' created a block of code that stored an expected error code.
# x = 1/0, 1 divided by zero will output the unditermine. 
# this case we use e as an alias to output the actual error message.

# Q6. Can you catch exection in a single except clause by specifying the exceptions as a tuple:
try:
    number = int(input("Enter the number: "))
    result = 1/number
except (ValueError, ZeroDivisionError) as e:
    print(f'Error incurred: {e}')
#--> This example has demonstrted that we can catch muiple expect clause to a single excep clause in side the tupel.

### Part Iv - What is the Raise Statment and How Does it Work?
#Date: 12/20/2025 : I need to comeback to this section after practise 
