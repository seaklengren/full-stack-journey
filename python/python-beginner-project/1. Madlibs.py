#---25/12/2025---#

## Part I: Programming concept:
# 1. What is string concatination?
 #--> String concatination is how we put string together.

# Give examples of string concatination:
language = 'python'
print("I learn "+ language) # Example1
print(f"I learn {language}") # Example2
print("I learn {}".format(language)) #Example3
print("I learn ", language) # Example4

# Part II: Project
# The goal of this project is creating a paragraph that allow user to changes some words
# to an actual word that related to them.
# In this project, we will learn how to assign variable, input() and string concatination.
n1 = input("Enter what you like studying: ")
adj = input("Describe your feeling when you understand the concept of the subjec: ")
num = input("How many topic you study today?: ")
n2 = input("What is the firt topic:? ")
n3 = input("What is the second topic?: ")
n4 = input("What is your third topic?: ")

madlibs = f"I like studying {n1} by myself because I felt {adj}. " \
          f"when I can understand the concept.Today I study {num} topics. " \
          f"These topic are {n2}, {n3}, {n4}."
print(madlibs)

