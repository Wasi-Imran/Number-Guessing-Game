import random

def computer_num(num_range):
    if num_range == 1:
        num = random.randint(1,9)
    elif num_range == 2:
        num = random.randint(10, 99)
    elif num_range == 3:
        num = random.randint(100, 999)
    else:
        num = random.randint(1000, 9999)
    return num


#-------------------------------------------------------
print("Welcome to the Number Guessing Game")
print("Enter a Number and See if Your Guess Matches the Computers")

length = 0
comp_num = None
called_num_function = 0
while True:
    if length == 0:
        length = input("How many digits do you want the number to be (1-4): ")
        if not length.isdigit():
            print("Length is not a valid digit")
            length = 0
            continue
    length = int(length)

    if length > 4 or length < 1:
        print("Length is outside the accepted range")
        length = 0
        continue

    if called_num_function == 0:
        comp_num = computer_num(length)
        called_num_function = 1

    user_guess = input("Enter your guess ")
    if not user_guess.isdigit():
        print("Please Enter a Valid Number")
        continue
    user_guess = int(user_guess)

    if user_guess == comp_num:
        print("Correct, You Guessed the Computers Number!")
        pass

    else:
        print("Incorrect, Try Again")
        continue

    continue_playing = input("Would you like to play again? (Type 'Continue' to go again, or press Space): ").lower()
    if continue_playing == "continue":
        length = 0
        called_num_function = 0
        continue
    else:
        print("Thank you for Playing")
        break