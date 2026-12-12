import random

def play_game():
    secret_number = random.randint(1, 100)
    max_attempts = 5
    attempts = 0
    print(secret_number)

    print('Welcome to the Number Game!')
    print(f'I am thinking of a number from 1-100. You have {max_attempts} to guess.\n')
    while attempts < max_attempts:
        try:
            guess = int(input('Guess the number: '))
        except ValueError:
            print('Invalid input. Please enter a whole number.')
            continue

        if guess > 100 or guess < 1 :
            print('Oops out of bounds! Please enter a number between 1 and 100')
            continue

        if guess == secret_number and attempts == 0:
            print(f"Winner! The number was {secret_number}. You got it on the first attempt, Bravo!")
            break
        elif guess == secret_number:
            print(f'Winner! The number was {secret_number}. It took you {attempts + 1} attempts, Good work!')
            break
        elif guess > secret_number:
            print(f'You number is too high. You have {(max_attempts - 1) - attempts} attempts remaining')
        elif guess < secret_number:
            print(f'Your number is too low. You have {(max_attempts - 1) - attempts} attempts remaining')

        attempts += 1
    else:
        print(f'Game over! The correct number was {secret_number}. Better luck next time :)')

play_game()



