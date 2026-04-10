import random

# Predefined word list
words = ["python", "apple", "tiger", "chair", "robot"]

# Random word choose
word = random.choice(words)
word_letters = list(word)

# Game variables
guessed_letters = []
wrong_guesses = 0
max_wrong = 6

print("🎮 Welcome to Hangman Game!")
print("Guess the word letter by letter.\n")

# Game loop
while wrong_guesses < max_wrong:
    display_word = ""

    # Show guessed letters
    for letter in word_letters:
        if letter in guessed_letters:
            display_word += letter + " "
        else:
            display_word += "_ "

    print("\nWord:", display_word.strip())
    print("Wrong guesses left:", max_wrong - wrong_guesses)
    print("Guessed letters:", guessed_letters)

    # Check win condition
    if all(letter in guessed_letters for letter in word_letters):
        print("\n🎉 Congratulations! You guessed the word:", word)
        break

    # Take input
    guess = input("Enter a letter: ").lower()

    # Validation
    if not guess.isalpha() or len(guess) != 1:
        print("⚠️ Please enter a single valid letter.")
        continue

    if guess in guessed_letters:
        print("⚠️ You already guessed that letter.")
        continue

    guessed_letters.append(guess)

    # Check correct or wrong
    if guess in word_letters:
        print("✅ Correct!")
    else:
        print("❌ Wrong!")
        wrong_guesses += 1

# Lose condition
if wrong_guesses == max_wrong:
    print("\n💀 Game Over! The word was:", word)