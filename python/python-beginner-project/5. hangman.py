# import random # import random module
# from words import words # import the variable words from word.py
# import string

# def get_valid_word(words):
#     word = random.choice(words) # Randomly chooses something from the list
#     while '-' in word or ' ' in word:
#         word = random.choice(words)
#         return word
# def hangman():
#     word = get_valid_word(words)
#     word_letters = set(word) # letters in the word.
#     alphabet = set(string.ascii_uppercase)
#     used_letters = set() # what has the user has been guest

#     lives = 6

#     # getting user input
#     while len(word_letters) > 0 and lives > 0: 
#         # letters used
#         print('You have', lives, 'used these letters:', ' '.join(used_letters))
#         # ' ' .join(['a', 'b', 'c', 'cd']) --> 'a b cd'

#         # what current word is (ie W - R D)
#         word_list = [letter if letter in used_letters else '-' for letter in word]
#         print('Current word: ', ' '.join(word_list))

#         user_letter = input('Guest a letter').upper()
#         if user_letter in alphabet - used_letters:
#             used_letters.add(user_letter)
#             if user_letter in word_letters:
#                 word_letters.remove(user_letter)
#             else:
#                 lives = lives - 1 # take a way one live if the user guest wrong.
#                 print('Letter is not in word.')
#         elif user_letter in used_letters:
#             print("You have already used that character. Please try again.")
#         else:
#             print('Invalid charactoer. Please try again.')
#     # gets here when len(word_letters) == 0 OR when lives == 0
#     if lives == 0:
#         print("You died, sorry. The was", word)
#     else:
#         print('You guessed the word', word, '!!')


# user_input = input("Type Something: ")
# print(user_input)
    

# get_valid_word()