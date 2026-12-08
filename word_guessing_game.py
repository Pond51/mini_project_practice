import random

name = input("What your name? : ")
print(f'Let\'s play {name}')

words = ['apple', 'game', 'python']

word = random.choice(words)

print("\nGuess the characters")

guesses = ''

turns = 12

while turns > 0:
    failes = 0

    for char in word:
        if char in guesses:
            print(char, end='')
        else:
            print("_", end='')
            failes += 1

    print()

    if failes == 0:
        print("You win")
        print(f"The word is : {word}")
        break

    guess = input("guess a character : ").lower()

    if len(guess) != 1:
        print("Please enter a single character.")
        continue

    if guess in guesses:
        turns -= 1
        print("Worng")
        print(f"You have {turns} more guesses")
        print("You already guessed that character.")
        
        continue

    if not guess.isalpha():
        turns -= 1
        print("Please input character not number.")
        continue

    guesses += guess

    if guess not in word:
        turns -= 1
        print("Worng")
        print(f"You have {turns} more guesses")

        if turns == 0:
            print("Game Over")
            print(f'The word is : [word]')