### Tuple
## Tuple is immutable Data Type. This means that the element in the tuple cannot be change when it created.
# Example of Tuble, 
developer = ('Alice', 34, 'Rust Developer')

# We we tring to update the value of the first index. The output will be type error.
programming_languages = ('Python', 'Java', 'C++', 'Rust')
programming_languages[0] = 'JavaScript'

# Access elemnet in the tupe
developer = ('Alice', 34, 'Rust Developer')
developer[0] # output is Alice

# Accessing elemnt from the the end of the tuple
developer[-1]

# Accessing the element in the tupe exceed the index
developer[3] # output IndexError: Tuple out of range

# Another way to create a tuple is by using tuple() constructor
name = 'jessica'
name = tuple(name)
print(name) # output is beak jessica into a single letter inside the tuple

# To check if the elment inside the tuple is unsing in keywords
programming = ('python', 'html')
'python' in programming # output is True
'java' in programming # False

