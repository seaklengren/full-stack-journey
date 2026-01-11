import random
import string
from words import words  # your list of words

def get_valid_word(word_list):
    """Pick a random word that has no '-' or spaces, and return it uppercase."""
    word = random.choice(word_list)
    while '-' in word or ' ' in word:
        word = random.choice(word_list)
    return word.upper()

def hangman():
    word = get_valid_word(words)
    word_letters = set(word)          # letters to guess
    alphabet = set(string.ascii_uppercase)
    used_letters = set()              # letters guessed by user
    lives = 6

    print("Welcome to Hangman!")

    while len(word_letters) > 0 and lives > 0:
        # show current status
        print("\nYou have", lives, "lives left")
        print("Used letters:", ' '.join(sorted(used_letters)))  # sorted for readability

        # show current word with blanks
        current_word = [letter if letter in used_letters else '-' for letter in word]
        print("Current word:", ' '.join(current_word))

        # get user input
        guess = input("Guess a letter: ").upper()

        # validate input
        if guess in alphabet - used_letters:
            used_letters.add(guess)
            if guess in word_letters:
                word_letters.remove(guess)
                print(f"Good job! '{guess}' is in the word.")
            else:
                lives -= 1
                print(f"Sorry, '{guess}' is not in the word.")
        elif guess in used_letters:
            print("You already guessed that letter. Try again.")
        else:
            print("Invalid character. Please enter a letter A-Z.")

    # end game messages
    if lives == 0:
        print("\nYou died. The word was:", word)
    else:
        print("\nCongratulations! You guessed the word:", word, "!!!")

# Start the game
if __name__ == "__main__":
    hangman()






