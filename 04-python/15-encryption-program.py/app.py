import random
import string
char = " " + string.punctuation + string.digits + string.ascii_letters
char = list(char)
key = char.copy()
print(f'char:{char}')
random.shuffle(key)

# encrypted
text = input("Enter the text: ")
encrypted_text = ""
for letter in text:
    index = char.index(letter) #?1. Find the index of every letter in char list.
    # if the use input a text with 4 charactors, there are 4 different index as the loop run 4 time.

    encrypted_text += key[index] #?2.  
print(f'encrypted_text: {encrypted_text}')

# Decrypt
decrypt_text = ''
text = input("Enter the text: ")
for letter in encrypted_text:
    index = key.index(letter)
    decrypt_text += char[index]
print(f'decrypt_text: {decrypt_text}')