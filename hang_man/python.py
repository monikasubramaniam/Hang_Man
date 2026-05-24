import random

# List of 5 predefined words
words = ["apple", "tiger", "chair", "plant", "beach"]

# Pick a random word
word = random.choice(words)

# Create blanks for guessed letters
guessed_word = ["_"] * len(word)

# Store guessed letters
guessed_letters = []

# Limit incorrect guesses
incorrect_guesses = 0
max_guesses = 6

print("🎮 Welcome to Hangman!")

# Game loop
while incorrect_guesses < max_guesses and "_" in guessed_word:
    print("\nWord:", " ".join(guessed_word))
    print("Guessed letters:", guessed_letters)
    print("Remaining guesses:", max_guesses - incorrect_guesses)

    guess = input("Enter a letter: ").lower()

    # Check valid input
    if len(guess) != 1 or not guess.isalpha():
        print("⚠️ Enter only one letter.")
        continue

    # Check repeated guess
    if guess in guessed_letters:
        print("You already guessed that letter.")
        continue

    guessed_letters.append(guess)

    # Correct guess
    if guess in word:
        print("✅ Correct!")

        # Fill matching letters
        for i in range(len(word)):
            if word[i] == guess:
                guessed_word[i] = guess
    else:
        print("❌ Wrong guess!")
        incorrect_guesses += 1

# Result
if "_" not in guessed_word:
    print("\n🎉 You won! The word was:", word)
else:
    print("\n😢 You lost! The word was:", word)