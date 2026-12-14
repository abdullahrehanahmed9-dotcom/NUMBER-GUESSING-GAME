import random
def number_guessing_game():
    print("Welcome to the Number Guessing Game!")
    print("Please enter a number between 1 and 25")
    number_to_guess =random.randint(1,25)
    attempts = 0
    max_attempts = 5
    while attempts < max_attempts:
        try:
            guess = int(input(f"Attempts {attempts+1}: Enter your guess) "))
        except ValueError:
            print("Please enter a valid integer")
            continue
        attempts += 1
        if guess == number_to_guess:
            print(f"congragulations!You guessed the number{number_to_guess}! in {attempts} attempts")
            break
        elif guess > number_to_guess:
            print("too high try again")
        else:
            print("too low try again")
    else:
        print(f"sorry, you have used all {max_attempts}.The number was{number_to_guess}")

number_guessing_game()
