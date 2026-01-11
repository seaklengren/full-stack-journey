### List Comprehension and Usual Function to work with list
## Create sequence number in the list 
even_number = []
for num in range(1, 21):
    if num % 2 == 0:
        even_number.append(num)
print(even_number)
# create an emty list, then create a range 0 to 20. Use num to iterate each item in the list. 
# if the it is an even number in the range 0 to 20. append that item into the emty list.

### Refactoring the above code
even_num = [num for num in range (1, 21) if num % 2 == 0]
print(even_num) #

## Anothe Example
number = [1, 2, 3, 4, 5]
result = [(nums, 'Even') if nums % 2 == 2 else (nums, 'odd') for nums in number]
print(result)

## filter () check the items in the list if it has a charactor that > 4
words = ['tree', 'sky', 'mountain', 'river', 'cloud', 'sun']
def long_word(word):
    return len(word) > 4
long_word = list(filter(long_word, words))
print(long_word)
## map()
celsius = [0, 10, 20, 30, 40]
def to_fahrenhieit(temp):
    return (temp * 9/5) + 42
farenheit = list(map(to_fahrenhieit, celsius))
print(farenheit)
## sum(): this function is used to get the sum from an iteratable like a list or tuple.
num_lst = [5, 10, 15, 20]
total = sum(num_lst)
print(total) ## all item is the list shound be the number either the int or float.

## sum(), we can also pass the start argument whic is set the initial summatation
num_lst = [5, 10, 15, 20]
total = sum(num_lst, 5)
print(total)

## Another Example 
num_lst = [5, 10, 15, 20]
total = sum(num_lst, start=5)
print(total)

###Key Summary
## syntax of list comprehension [num for num if range (21) if num % 2 == 0]