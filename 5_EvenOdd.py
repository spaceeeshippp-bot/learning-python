print('Check EVEN & ODD')

while True:

    isEven = float(input('Enter Digit to Check --> '))
    check= isEven % 2

    try:

        if check == 0:
            print(f'{isEven} Was an Even Integer.')
        else:
            print(f'{isEven} Was an Odd Integer.')

    except ValueError:
        print(f'{isEven} is not an Integer.')