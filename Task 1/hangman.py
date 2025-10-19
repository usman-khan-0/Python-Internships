import random

def hangman():
    # 1️⃣ Predefined word list
    words = ["python", "hangman", "program", "developer", "coding"]

    # 2️⃣ Randomly select a word
    word = random.choice(words)
    word_letters = set(word)  # unique letters in the word
    guessed_letters = set()
    incorrect_guesses = 0
    max_incorrect = 6

    print("🎯 Welcome to Hangman!")
    print("Guess the word, one letter at a time.")
    print("_ " * len(word))

    # 3️⃣ Game loop
    while incorrect_guesses < max_incorrect and word_letters:
        print("\nGuessed letters:", " ".join(sorted(guessed_letters)))
        guess = input("Enter a letter: ").lower()

        # Validate input
        if len(guess) != 1 or not guess.isalpha():
            print("❌ Please enter a single alphabet letter.")
            continue

        # Check if guessed already
        if guess in guessed_letters:
            print("⚠️ You already guessed that letter!")
            continue

        guessed_letters.add(guess)

        if guess in word_letters:
            word_letters.remove(guess)
            print("✅ Good guess!")
        else:
            incorrect_guesses += 1
            print(f"❌ Wrong! You have {max_incorrect - incorrect_guesses} tries left.")

        # Display current progress
        current_state = [letter if letter in guessed_letters else "_" for letter in word]
        print("Word:", " ".join(current_state))

    # 4️⃣ End of game
    if not word_letters:
        print(f"\n🎉 Congratulations! You guessed the word: {word.upper()}")
    else:
        print(f"\n💀 Game Over! The word was: {word.upper()}")

# Run the game
if __name__ == "__main__":
    hangman()
