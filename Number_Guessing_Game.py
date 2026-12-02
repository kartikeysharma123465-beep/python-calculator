import random
import string
from collections import Counter

best_score = 0

def play_game():
    global best_score
    secret = random.randint(1, 100)
    attempts = 0
    score = 100
    won = False

    while attempts < 7:
        guess = input("Guess (1-100): ")
        if not guess.isdecimal() or not 1 <= int(guess) <= 100:
            print("1 se 100 ka number daalo")
            continue
        guess = int(guess)
        attempts += 1

        if guess == secret:
            print("Correct!")
            won = True
            break
        elif guess > secret:
            print("Too high")
        else:
            print("Too low")
        score -= 10  # galat guess par -10

    if not won:
        score = 0
        print("Haar gaye! Number tha", secret)
    best_score = max(best_score, score)
    print("Attempts:", attempts)
    print("Score:", score, "Best:", best_score)

def count_words():
    try:
        with open("sample.txt", encoding="utf-8") as f:
            text = f.read().lower()
    except FileNotFoundError:
        print("sample.txt nahi mili")
        return

    # punctuation hatao
    text = text.translate(str.maketrans("", "", string.punctuation))
    counts = Counter(text.split())
    if not counts:
        print("File khali hai")
        return

    print("Total words:", sum(counts.values()))
    print("Unique words:", len(counts))
    for word, n in counts.most_common(10):
        print(f"{word:<15}{n:>5}")

while True:
    print("\n1. Play game\n2. Count words\n3. Quit")
    choice = input("Choice: ")
    if choice == "1":
        while True:
            play_game()
            if input("Phir khelna hai? (y/n): ").lower() != "y":
                break
    elif choice == "2":
        count_words()
    elif choice == "3":
        break
    else:
        print("1, 2 ya 3 daalo")
