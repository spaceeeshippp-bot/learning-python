
import random

secret_num = random.randint(1, 100)
hint = secret_num % 2
payment_done = False

print('===> WELCOME <===')

while True:
    print('1. Guess The Number')
    print('2. Get Hint')
    print('3. Exit\n')

    user = int(input('choose-option > '))

# for option 1 : free tier
    if user == 1:

        guess = int(input('Guess the number > '))
        if guess < secret_num:
            print('Too Low!')
        elif guess > secret_num:
            print('Too High!')
        elif guess==secret_num:
            print('\n====> Great! You guessed it correct.\n')
        else:
            print('Invalid Input.')
# for option 2 : premium tier
    elif user==2:
        pay = input('Pay Rs. 100/- to continue > ')
        if pay == '100':
            payment_done= True
            if hint==0:
                print('The secret number is an even integer.')
            else:
                print('The secret number is an odd integer.')

            guess = int(input('Guess the number > '))
            if guess < secret_num:
                print('Too Low!')
            elif guess > secret_num:
                print('Too High!')
            elif guess==secret_num:
                print('Great! You guessed it correct.')
            else:
                print('Invalid Input.')
                
        else:
            print('Not eligible!')

# for option 3 : exit
    elif user==3:
        print('Game Exited.')
        break

    else:
        print('Choose Correct Option.')