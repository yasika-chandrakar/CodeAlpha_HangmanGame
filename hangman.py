import random

words = ["butterfly", "rainbow", "mountain", "aeroplane", "chocolate"]
word = random.choice(words)

guessed = []
attempts = 6

print("Welcome to Hangman Game")

while attempts > 0:
    display = ""
    for letter in word:
        if letter in guessed:
            display += letter + " "
        else:
            display += "_ "
    print(display)

    guess = input("Guess a letter: ").lower()

    if guess in guessed:
        print("Already guessed!")
    elif guess in word:
        guessed.append(guess)
        print("Correct guess!")
    else:
        guessed.append(guess)
        attempts -= 1
        print("Wrong guess! Attempts left:", attempts)

    if "_" not in display:
        print("You won! Word was:", word)
        break

if attempts == 0:
    print("You lost! Word was:", word)
