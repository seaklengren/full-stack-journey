### Common Method Woring with Tuple

## Coun(): This method is used to count how many times items occured in the tuple
fruits = ("apple", "book", "apple")
print(fruits.count("apple")) # This code find how many apple in the tuple. Out is 2
# If no argument pass to count(). The output will be TypeError

## Index(): This method is used to find the index of a specific item in the tuple
print(fruits.index("apple")) # The output is 0 becuase it find only the first occurence
# if the argument passed in the method did not occured in the the tuple. The value will be ValueErro

programming_languages = ('Rust', 'Java', 'Python', 'C++', 'Rust', 'Python')
programming_languages.index('Python', 3) # This mean that "Search the word Python from index 3 in the tuple"

programming_languages = ('Rust', 'Java', 'Python', 'C++', 'Rust', 'Python', 'JavaScript', 'Python')
programming_languages.index('Python', 2, 5) # This mean that "Search the word Python from index 2 and stop at index 5

##  sorted(): is a function that always a new list of sorted values. 
## This is different from sort() method which sort element of list and does not return a new list
programming_languages = ('Rust', 'Java', 'Python', 'C++', 'Rust', 'Python')
sorted(programming_languages, key=len)

programming_languages = ('Rust', 'Java', 'Python', 'C++', 'Rust', 'Python')

print(sorted(programming_languages, reverse=True))
# key = len, or reverse = TRUE. This is the behavour that we would the set how the sort work.

### Key Summay
## Common method with Tuble are count(), index(), sorted()
