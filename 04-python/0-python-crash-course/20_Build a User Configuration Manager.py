# Title: Build a User Configuration
# Date: 12/12/2025

# Problem: What is the aim of the project?
#--> The project is aim to created the fuction allow user to add_setting, delete setting, update setting and view setting.

# What problem did I face during wokring on this project.
#--> During working on this project I face many problems. Firsly, I do no really understand the problem state or what the project really try to achieve.
# Secondlt, the wording is hard to understand and it is even harder when I try to transalte to the code.
# I spent about 15 min try to understand the question and try to code but I do not know how to start.
# Firstly, I know that I need to define a funcation name add_setting with two parameters, tuple and dictionary.
# The problem was I never working see any code have the paratmenter as the dictionary and tuple.
# Ater do the reasearch and reading the freecodecamp forum I understand that we that the two parameter in the add_setting funcation
# is not decare data type inside the funcation
# Next, there is a code key, value = pair where pair is a tupe which is one paratment that in the funcation.
# I accually do know. but now I learn that the key, value = pair is unpacking. This case pair have only 2 items so that whe we
# unpack we only assign two variable.
# Next problem, is regarding the return statment is f-string. I was cofuse with the f-string syntact and the given question. but now I know that 
# the code was correct but it was not pass because freecodecampe need the exact characor
# Next problem: There is a question statment that need to remove item from dictinary. I cannot rememer the which method to use
# I read couplt online article and I found that we can use pop(). Ex: setting.pop([key])
# and i am to confident to with the last funcation view_setting. 



# test function
test_settings = test_settings = {
    'theme': 'light', 
    'notifications': 'enabled', 
    'volume': 'high'}
# Add stting funcation
def add_setting(setting,pair):
    key, value = pair
    key = key.lower()
    value = value.lower()
    if key in setting:
        return f"Setting '{key}' already exists! Cannot add a new setting with this name."
    else:
        setting[key] = value
        return f"Setting '{key}' added with value '{value}' successfully!"

# update function
def update_setting(setting, pair):
    key, value = pair
    key = key.lower()
    value = value.lower()
    if key in setting:
        setting[key] = value
        return (f"Setting '{key}' updated to '{value}' successfully!")
    else:
        return f"Setting '{key}' does not exist! Cannot update a non-existing setting."

# deleted function
def delete_setting(setting, key):
    key = key.lower()
    if key in setting:
        setting.pop(key)
        return f"Setting '{key}' deleted successfully!"
    else:
        return "Setting not found!"

# view setting funcation
def view_settings(settings):
    if not settings:
        return "No settings available."

    output = "Current User Settings:\n"
    for key, value in settings.items():
        output += f"{key.capitalize()}: {value}\n"

    return output



