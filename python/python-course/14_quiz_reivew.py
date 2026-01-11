programming_languages = ('Rust', 'Java', 'Python', 'C++', 'Rust', 'Python')
programming_languages.index('Python', 3) # Serch for 'Python from the index 5' output is 5
### Syntax: tuple.index(value, start, end(optional))
## In this case, this mean that earch for the word python start from the index 3

### The function used to iterate over multiple iterables in parallel is: zip()

student = ['a', 'b', 'c']
student_score = [10, 20, 30]
for student, student_score in zip(student, student_score):
    print(student, student_score)

### remove method() with with list

numbers = [1, 2, 3, 4, 5, 5, 5]
numbers.remove(5)

print(numbers) ## if there is a duplicate record of the items in the list, and we use remove method(). It will only remove only one items
