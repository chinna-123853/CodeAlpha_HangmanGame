#import random variable
import random
#create a list of five predefined words
words=["python","apple","computer","coding","program"]
#select one random word
secret_word=random.choice(words)
#stored guessed letters 
guessed_letters=[]
#Maximum incorrect attempts
attempts=6
print("===== HANGMAN GAME =====")
#start the game loop
while attempts>0:
    display_word=""
    #display guessed letters
    for letter in secret_word:
        if letter in guessed_letters:
            display_word += letter + " "
        else:
            display_word+="_"
    print("\nWord:",display_word)
    print("Remaining attempts:",attempts)
    if all(letter in guessed_letters for letter in secret_word):
        print("Congratulations! You won!")
        break
    #get the user input
    guess=input("Guess a letter: ").lower()
    if len(guess) != 1  or not guess.isalpha():
        print("Please Enter a Single Alphabet.")
        continue
    if guess in guessed_letters:
        print("You already guessed this letter.")
        continue
    guessed_letters.append(guess)
    #check whether guess is correct
    if guess in secret_word:
        print("Correct guess!")
    else:
        print("Wrong guess!")
        attempts -= 1
#display win or lost
if attempts == 0:
    print("\n You lost!")
    print("The correct word was:",secret_word)

