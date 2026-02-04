import random

print('Welcome to ROCK,PAPER,SCISSORS!!!')
choices = ('r','p','s')
user_second_choice = 'y'

emoji_map = {'r' : '\U0001FAA8', 'p' : '\U0001F4C4', 's' : '\u2702'}

while user_second_choice == 'y':

    user_choice = input('Rock, paper or Scissors? (r/p/s): ').lower()

    if user_choice not in choices:
        print('Invalid choice!')
        continue

    else:
        computer_choice = random.choice(choices)

    print(f'You chose {emoji_map[user_choice]}')
    print(f'I chose {emoji_map[computer_choice]}')

    if user_choice == computer_choice:
        print('Ohhh noooo, Its a tie')

    elif user_choice == 'r' and computer_choice == 'p':
        print('I win')

    elif user_choice == 'r' and computer_choice == 's':
        print('You win')

    elif user_choice == 's' and computer_choice == 'r':
        print('I win')

    elif user_choice == 's' and computer_choice == 'p':
        print('You win')

    elif user_choice == 'p' and computer_choice == 's':
        print('I win')

    elif user_choice == 'p' and computer_choice == 'r':
        print('You win')

    user_second_choice = input('Do you wanna play again? ( y,n ): ').lower()

    
# print choices(emohis)
# ask if they want to continue
# If not 
# Terminate

