import random

correct = random.randint(1, 100)

guess = int(input("Guess a number: "))

while guess != correct:
    if guess < correct:
        print("Guess higher")
    else:
        print("Guess lower")

    guess = int(input("Guess a number: "))

print("Correct")