import random

print("Welcome to the Number Guessing Game!")
print("The system has generated a number between 1 and 100.")
print("You have a maximum of 8 attempts.\n")

number = random.randint(1, 100)
attempts = 8

while attempts > 0:
    guess = int(input("Enter your guess: "))

    if guess > number:
        print("Too High")
    elif guess < number:
        print("Too Low")
    else:
        print(f"Congratulations! You Win. {guess} is the correct number.")
        break

    attempts -= 1
    if attempts > 0:
        print(f"Only {attempts} attempts remaining.\n")
    else:
        print(f"Game Over. You lose! The correct number was {number}.")
