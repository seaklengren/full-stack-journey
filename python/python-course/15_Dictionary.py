        ### Dictionary
    ### Questions
    ## How are elements primarily organised and access in a python dictionary??
        # Using key-value pair, where keys unique
    ## What is the primarily characteristic of a Python dictionary that makes it different from a list or tuple
        # Dictionary allows fast look up using key
    ## Which are the method is used to retrived a value associate with a key, and provide a default value if the key is not found.
        #get()
### Review
# 1. What is the dictionary?
#--> It is a build in data structur in Python with with pair value. the key and it value. Python dictionary is very similar with diction
    # because it use the key to find the meaning of the key.
# 2. Please give one example of Python dictionary and describe it characteristics.

student = {'Name':'John',
           'Address':'Melbourne',
           'Age':15,
           'Exam Score': 60
           }
print(len((student)))
print(type(student))
    ## In this example, I created the variable name student that contain the value as dictionary. 
    ## The main feature of the dictionary is the key and its values, for example name is key and has its value John
    ## It is not neccessrily to have a variable when creating dictionary but it is useful to store it in the memory when we want to use it again.

# 3 .What is another way to create the dictionary
list_student = [("Name", "John"), ("Address", "Melbourne"), ("Age", 15), ("Exam Score", 60)] 
## In this case, we had a list where it is value is tuple and in the tuple is a pair of value
## We can use dic() dictionary constructor to turn list_to dict_list
dict_student = dict(list_student)
print(dict_student)
type(dict_student)

# 4. How can we access the key value pair of the dictionary
student['Name'] # In this case, we use bracket notation the find the value pair.

# 5. Can you update the vlaue in the dictionary
student['Age'] = 12 # Yes we can update the value in Python dictionary by using assigment opertion and assign the new value to its keys.

# 6. When we try to assign the new value to the dictionary, what happend if the key does not exist?
student['Gender'] = 'M'
print(student) # In this case, we will created a new key to the dictionary

# 7. What are common method to perform common operation in the dictionary

    # get(): This method retrive the value associcate with the key, syntax: dictonary.get(key, default)
student.get("Age") # The output is 12, get the value of the key
                    # In this case, if the key (Age) does not exist the output will be emty
student.get('No Key',[]) # In this case, the out is [], becuae it is no key in the dictionary and we want to return emty list[]

    # keys() and value(): These methods will return all key and value in the dictionary

student.keys() # This will return all the key in the studet
student.values() # This will return all the value 

    # items()
student.items() # This will return the object with all the key-value pair in the dictionary

    # clear(): This method will clear all the key and value in the dictionary
student.clear() # This will return the emty becuase we clear the key and value in the student variable 

    # ???pop(): this methods remove the key-vlaue pair with the key that I specify 

    ### popitem()

    ### update()


    ### How to remove items from dictionary:
    ## There are 3 methods to reomove items from the dictionary:
    # 