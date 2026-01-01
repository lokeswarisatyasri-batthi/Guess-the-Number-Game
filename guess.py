import random

print("Welcome to the Guess the Number Game.")
print("I am thinking of a number betweeb.")
start = int(input("Enter the starting number of the range: "))
end = int(input("Enter the ending number of the range: "))

number = random.randint(start, end)
attempts = 0

while True:
    try:
        guess = int(input("Enter your guess: "))
        attempts += 1

        if guess < number:
            print("Your guess is too low. Try again.\n")
        elif guess > number:
            print("Your guess is too high. Try again.\n")
        else:
            print("Congratulations! You guessed the number correctly.")
            print(f"It took you {attempts} attempts.")
            break

    except ValueError:
        print("Please enter a valid number.\n")

