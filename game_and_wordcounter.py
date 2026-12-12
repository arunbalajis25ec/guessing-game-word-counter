"""Number guessing game + word counter, combined behind a start menu."""

import random
import string
from collections import Counter

# ---------- Step 1: game rules ----------
LOW, HIGH = 1, 100
MAX_ATTEMPTS = 10
START_SCORE = 100
PENALTY = 10  # points lost per wrong guess


def play_game(best_score):
    """Play one round. Returns the (possibly updated) best score."""
    # Step 2: pick the secret number once, before the loop
    secret = random.randint(LOW, HIGH)
    attempts = 0
    wrong = 0
    print(f"\nI'm thinking of a number between {LOW} and {HIGH}.")
    print(f"You have {MAX_ATTEMPTS} attempts.")

    # Step 3: guess loop
    while attempts < MAX_ATTEMPTS:
        text = input(f"Attempt {attempts + 1}/{MAX_ATTEMPTS} - your guess: ").strip()
        if not text.isdigit():
            print("Please enter a whole number (invalid input is not counted).")
            continue
        guess = int(text)
        if guess < LOW or guess > HIGH:
            print(f"Stay between {LOW} and {HIGH}.")
            continue

        attempts += 1  # count every valid guess
        if guess > secret:
            print("Too high")
            wrong += 1
        elif guess < secret:
            print("Too low")
            wrong += 1
        else:
            print("Correct!")
            # Step 4: scoring
            score = max(0, START_SCORE - PENALTY * wrong)
            print(f"You won in {attempts} attempt(s). Score: {score}")
            if best_score is None or score > best_score:
                best_score = score
                print("New best score!")
            return best_score

    print(f"Out of attempts! The number was {secret}. Score: 0")
    if best_score is None:
        best_score = 0
    return best_score


def game_loop():
    best = None
    while True:
        best = play_game(best)
        print(f"Best score so far: {best}")
        again = input("Play again? (y/n): ").strip().lower()
        if again != "y":
            break


# ---------- Steps 5-7: word counter ----------
def count_words(filename):
    # Step 5: read the file safely
    try:
        with open(filename, encoding="utf-8") as f:
            text = f.read()
    except FileNotFoundError:
        print(f"Could not find '{filename}'. Check the name and that it is in this folder.")
        return

    # Step 6: clean and count
    text = text.lower().translate(str.maketrans("", "", string.punctuation))
    words = text.split()
    if not words:
        print("The file has no words.")
        return
    counts = Counter(words)

    # Step 7: top 10 in aligned columns
    print(f"\n{'Rank':<6}{'Word':<20}{'Count':>6}")
    print("-" * 32)
    for rank, (word, n) in enumerate(counts.most_common(10), start=1):
        print(f"{rank:<6}{word:<20}{n:>6}")
    print("-" * 32)
    print(f"Total words:  {len(words)}")
    print(f"Unique words: {len(counts)}")


# ---------- Step 8: start menu ----------
def main():
    while True:
        print("\n=== MENU ===")
        print("1  Play the game")
        print("2  Count words in a file")
        print("3  Quit")
        choice = input("Choose 1, 2 or 3: ").strip()
        if choice == "1":
            game_loop()
        elif choice == "2":
            name = input("File name (press Enter for sample.txt): ").strip()
            count_words(name or "sample.txt")
        elif choice == "3":
            print("Goodbye!")
            break
        else:
            print("Invalid choice, try again.")


if __name__ == "__main__":
    main()
