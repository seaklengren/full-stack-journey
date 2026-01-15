### Enumerate and Zip Function
## create a variable lanugage as a list
lanuages = ['Spanish', 'English', 'Russian', 'Chinese'] 
for language in lanuages:
    print(language)
## What happend if we want to keep track of an index of the element?
## We need to create a variable and assign the value as 0 to track
lanuages = ['Spanish', 'English', 'Russian', 'Chinese'] 
index = 0
for language in lanuages:
    print(f'index{index} and {language}')
    index += 1 # index = index + 1
    ### output
    '''
    index0 and Spanish
    index1 and English
    index2 and Russian
    index3 and Chinese
    '''
##??? (index +=1) is equal index = index + 1, the question is why the first output is index0 Spanish, why not Index1 spanish
## Ans index += 1 happens after the print, not before

## enumerate(): this func can keep track the index and return an enumerate object
languages = ['Spanish', 'English', 'Russian', 'Chinese']
list(enumerate(languages)) #output: [(index, element)], return enumerate object list and inside that list is tupe

languages = ['Spanish', 'English', 'Russian', 'Chinese']
for index, language in enumerate(languages):
    print(f'Index {index} and language {language}')
## The comma in for index, language tells Python: “take the tuple and split it into two variables
## var index is count(1,2,3) and language 

### Sor far, we have only interate only one list, but we can iterage over multiple iterabales in parallel. 
### To do that we use zip(). zip(): return list into a pair of element and return an iterator of tuple
developers = ['Naomi', 'Dario', 'Jessica', 'Tom']
ids = [1, 2, 3, 4]
zip_developers_ids = list(zip(developers,ids))
print(zip_developers_ids)
#??? short practise: Turn zip_developers_ids into two separate list
name, id = zip(*zip_developers_ids), ### assign two variable, name and id, then unzip the var zip_developers_ids
name = list(name)
id = list(id)
print(name)
### zip() and for loop
developers = ['Naomi', 'Dario', 'Jessica', 'Tom']
ids = [1, 2, 3, 4]
for name, ids in zip(developers, ids):
    print(f'Name: {name}')
    print(f'ID: {ids}') # Zip combind the two list into pairs of the elements and returns an iterator fo tuples.
    # The for loop then unpacks each tuple into name and id

### enumerate() and zip() are powerful when combine with loop
### enumerate() use to track of the index for an iterable and return an enumerate object
### emumerate() also accepts an optional start argument that specifies the starting value count. If the argument is omo
    #ommit then count the argument is beginn 0
### zip(): what is function does? It used to iterable over multiple iterable in parallel.