### Build a Pin Extractor
# In this workshop, I am going to build pin extractor, the pin digits are hidden in each line of a poem

## Step1: Define the funtion name pin_extractor
def pin_extractor(poem):
    pass

## Stept2: Create a variable to hold a secret code while we decode so we can remove pass
def pin_extractor(poem):
    secret_code = ''

## Step3: create a variable peom outside the function for dubugging purposes
    # Requirement:
        # Careate a varibale name peom outside the function withe value they provide use "multi-line string"
        # Call function pin_extractor with an argument poem 
def pin_extractor(poem):
    secret_code = ''
    
poem = """Stars and the moon
shine in the sky
white and bright
until the end of the night"""
pin_extractor(poem)

## Step 4: 
    # Requirement:
        # creating a variable lines and apply spilt() method to parameter map 
def pin_extractor(poem):
    secret_code = ''
    lines = poem.split('\n')
poem = """Stars and the moon
shine in the sky
white and bright
until the end of the night"""
print(pin_extractor(poem))

### Step 5: Working on each line independently
 #Requirment:
 #inside the function, create a loop the iterate all items in the loop
def pin_extractor(poem):
    secret_code = ''
    lines = poem.split('\n')
    for line in lines:
        print(line)

poem = """Stars and the moon
shine in the sky
white and bright
until the end of the night"""

pin_extractor(poem)

### Step 6: The nth Step 6 The nth digit of the pin is hidden as the length of the nth word in the nth line.
def pin_extractor(poem):
    secret_code = ''
    lines = poem.split('\n')
    for line in lines:
        words = line.split()
        print(words) 
        print(line)

poem = """Stars and the moon
shine in the sky
white and bright
until the end of the night"""

pin_extractor(poem)

### Stept 7: Review enumrate()
# eunumrate() allows to keep track the index while looping over an iteratable.
# Example of eunumerate()
student = ["a", "b", "c", "d"]
for index,name in enumerate(student):
    print(index, name)

def pin_extractor(poem):
    secret_code = ''
    lines = poem.split('\n')
    for line_index, line in enumerate(lines):
        print(line_index, line)
    for line in lines:
        print(line)
        words = line.split()
        print(words)

poem = """Stars and the moon
shine in the sky
white and bright
until the end of the night"""

pin_extractor(poem)

### Stept 8: In last line of the loop, update the print so that it prints the word inside the words list at index line_index.
def pin_extractor(poem):
    secret_code = ''
    lines = poem.split('\n')
    for line_index, line in enumerate(lines):
        print(line_index, line)
        words = line.split()
        print(words[line_index])


poem = """Stars and the moon
shine in the sky
white and bright
until the end of the night"""

pin_extractor(poem)

### Step 9: Update the second print to print the lengt the words
# Review
# len() function give the length of the sring.

### Step 10: update the data type
## When printing the len of the function is return int. We need to convert it to string.

### Step 12: Remove the two print and return secret_code.
# This stpe is important to ensure that the indentation is correct. The indentation should be outside the loop
# And it is inside the function.

### Step 13: Print the functoion and evaluate what happend
# the output was 5262

### Stept 14:
# What does it mean an edge case to consider?
    # Requriement
        # Remove the words bright from the poem
        # put if statement (if len(word) > line_index)

### Step 15:  

def pin_extractor(poem):
    secret_code = ''
    lines = poem.split('\n')
    for line_index, line in enumerate(lines):
        words = line.split()
        if len(words) > line_index:
            secret_code += str(len(words[line_index]))
        else:
            secret_code  += '0'

poem = """Stars and the moon
shine in the sky
white and
until the end of the night"""

print(pin_extractor(poem))

### Step 16:
# what is the global scope?
#--> mainly just add all the new variable to the code editor and comment out the print()

### Stept 17:
#? I am stucking now I do now what their requirment is
##--> My idea was modify parameter poem to poems and create a vairbale (list), poems = [poem1, 2,..]
#--> But it is not neccary like that. Under the function, use for loop "for poem in poems:" 
#--> Then inden all other code inside the function to loop

### Step 18: 
## Review # append() fuction is a method that is used with list nor with string.
## I found that my error was I create an emty string to a varaible secret_codes so that 
## the append() is not work. 


### Step 19
## There is a new concept that I do not know. Global Variable