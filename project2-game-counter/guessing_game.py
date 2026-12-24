import random

secret = random.randint(1, 100)
attempts = 0

while True:
    try:
        guess = int(input("Guess a number (1-100): "))
    except ValueError:
        print("Please enter a whole number.")
        continue

    attempts += 1

    if guess < secret:
        print("Too low!")
    elif guess > secret:
        print("Too high!")
    else:
        score = max(0, 100 - (attempts - 1) * 10)
        print("Correct! You win!")
        print("Attempts:", attempts)
        print("Score:", score)
        break