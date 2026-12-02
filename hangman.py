import random


def play_hangman():
  # 5 predefined words
  words = ["python", "coding", "intern", "github", "script"]
  secret_word = random.choice(words)

  guessed_letters = []
  incorrect_guesses = 0
  max_incorrect = 6

  print("=== Welcome to Hangman Game ===")
  print("Guess the word one letter at a time.")
  print(f"You have {max_incorrect} incorrect guesses allowed.\n")

  while incorrect_guesses < max_incorrect:
    # Display current word progress
    display_word = ""
    for letter in secret_word:
      if letter in guessed_letters:
        display_word += letter + " "
      else:
        display_word += "_ "

    print("Word:", display_word.strip())
    print(f"Incorrect guesses left: {max_incorrect - incorrect_guesses}")
    print("Guessed letters:", ", ".join(guessed_letters) if guessed_letters else "None")

    # Check if player has won
    if "_" not in display_word:
      print(f"\nCongratulations! You guessed the word '{secret_word}'!")
      break

    guess = input("\nEnter a single letter: ").lower().strip()

    # Validate input
    if len(guess) != 1 or not guess.isalpha():
      print("Invalid input! Please enter a single alphabet letter.\n")
      continue

    if guess in guessed_letters:
      print(f"You already guessed '{guess}'. Try a different letter.\n")
      continue

    guessed_letters.append(guess)

    if guess in secret_word:
      print(f"Good job! '{guess}' is in the word.\n")
    else:
      incorrect_guesses += 1
      print(f"Wrong guess! '{guess}' is not in the word.\n")

  # Loss condition
  if incorrect_guesses == max_incorrect:
    print(f"Game Over! You ran out of guesses. The word was '{secret_word}'.")


if __name__ == "__main__":
  play_hangman()