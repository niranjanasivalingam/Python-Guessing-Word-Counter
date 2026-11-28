
import random
import string
from collections import Counter


# Number Guessing Game

def guessing_game(best_score):

    while True:
        secret_number = random.randint(1, 100)
        attempts = 0
        max_attempts = 7
        score = 100
        won = False

        print("\n===== NUMBER GUESSING GAME =====")
        print("Guess a number between 1 and 100")
        print("You have 7 attempts.")
        print("Every wrong guess reduces 10 points.")

        while attempts < max_attempts:
            try:
                guess = int(input("Enter your guess: "))

                if guess < 1 or guess > 100:
                    print("Enter a number between 1 and 100.")
                    continue

                attempts += 1

                if guess == secret_number:
                    print("Congratulations! Correct guess!")
                    won = True
                    break

                elif guess < secret_number:
                    print("Too low! Try again.")

                else:
                    print("Too high! Try again.")

                score = max(0, score - 10)
                print("Current score:", score)

            except ValueError:
                print("Invalid input! Enter a whole number.")

        if won:
            print("Your final score:", score)

            if score > best_score:
                best_score = score
        else:
            score = 0
            print("Game over!")
            print("Secret number was:", secret_number)
            print("Your final score:", score)

        print("Best score:", best_score)

        play_again = input("Play again? (yes/no): ").lower()

        if play_again != "yes":
            break

    return best_score


# Word Frequency Counter
def count_words(path):

    try:
        with open(path, encoding="utf-8") as f:
            text = f.read().lower()

    except FileNotFoundError:
        print("File not found:", path)
        return None

    text = text.translate(
        str.maketrans("", "", string.punctuation)
    )

    words = text.split()

    return Counter(words)


# Display Word Count
def word_counter():

    path = input("Enter text file name (sample.txt): ")

    counts = count_words(path)

    if counts is not None:

        print("\nTotal words:", sum(counts.values()))
        print("Unique words:", len(counts))

        print("\nWord           Count")

        for word, count in counts.most_common(10):
            print(f"{word:<15}{count:>5}")


# Main Menu
def main():

    best_score = 0

    while True:

        print("\n===== PYTHON TOOLKIT =====")
        print("1. Number Guessing Game")
        print("2. Word Frequency Counter")
        print("3. Quit")

        choice = input("Enter your choice: ").strip()

        if choice == "1":
            best_score = guessing_game(best_score)

        elif choice == "2":
            word_counter()

        elif choice == "3":
            print("Thank you! Goodbye!")
            break

        else:
            print("Invalid choice! Select 1, 2 or 3.")


# Start Program
if __name__ == "__main__":
    main()
