import random

rolls = 0
total_score = 0
history = []

print('Welcome to Dice Rolling Game')

while True:
    choice = input('Roll the dice? (y/n): ').lower()

    if choice == 'y':
        rolls += 1
        die1 = random.randint(1, 6)
        die2 = random.randint(1, 6)
        roll_sum = die1 + die2

        total_score += roll_sum
        history.append((die1,die2))
        
        print(f'Roll #{rolls}: ({die1}, {die2}) -> Sum: {roll_sum}')

        if roll_sum == 12:
            print('JACKPOT! Double six!')

    elif choice == 'n':
        print('\nThanks for playing!')
        print(f'Total rolls: {rolls}')
        print(f'Total score: {total_score}')
        print('Game history:')
        for i, roll in enumerate(history, start=1):
            print(f'  Roll {i}: {roll}')

        break
    else:
        print('Invalid Choice!')