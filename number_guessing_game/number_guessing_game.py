import random

print('Welcome to the number Guessing Game')

print('Choose Difficulty Level:')
print('Level 1: Easy (1-50)')
print('Level 2: Easy (1-100)')
print('Level 3: Easy (1-500)')
        

while True:
    try:
        level_choice = int(input('Choice 1/2/3?'))
        if level_choice == 1:
            number_to_guess = random.randint(1,50)
            break

        elif level_choice == 2:
            number_to_guess = random.randint(1,100)
            break

        elif level_choice == 3:
            number_to_guess = random.randint(1,500)
            break

        else: 
            print('please Choose Difficulty Level')
    except ValueError:
            print("Enter a number only")

attempts = 0
        
while True:
    try:
        guess = int(input(f'Guess the number(Level: {level_choice}): '))
        attempts += 1

        if guess < number_to_guess:
            print('Too low')
        elif guess > number_to_guess:
            print('Too high')
        else:
            print(f'Congratulations! You guessed it in {attempts} attempts!!!')
            break
    except ValueError:
        print('Please enter valid number')

    





