import random
words = ["apple", "banana", "cherry", "date", "fig", "grape"]
word = random.choice(words)
represent = '_' * len(word)
guesses = 10
guessed_letters = []
play_game = False

response = input("Do you want to play Hangman? (yes/no): ").lower()
if response == 'yes':
    play_game = True
elif response == 'no':
    play_game = False
    print("Maybe next time!")
else:
    print("Invalid Value")

while play_game is True and guesses > 0:
    print(f"You have {guesses} tries to guess the word")
    print(f"Your word has {len(word)} letters. Here you go {represent}")
    guessed_letter = input("Guess a letter: ").lower()

    if not guessed_letter.isalpha() or len(guessed_letter) != 1:
            print("Invalid Input. Try agian") 
            continue
    
    if guessed_letter not in word:
        guesses -= 1
        print(f"Sorry! The letter in not in the word.\nTry again! You have {guesses} tries left")
        guessed_letters.append(guessed_letter)
        continue

    if guessed_letter in word:
        print(f"Congratulation! You guessed the correct letter!")
        guessed_letters.append(guessed_letter)
        represent = ''.join(letter if letter in  guessed_letters else '_' for letter in word)
        if '_' not in represent:
            print(f"Congratulations! You guessed the word correctly.\nYour word was '{word}'")
            break
  
    
if guesses == 0:
    print(f"Sorry! You are out of tries. The word was '{word}'. Better luck next time!")

        

