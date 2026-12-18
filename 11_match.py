while True:
    user = input('Enter a number between 1-7: ')
    match user:
        case '1':
            print('Its Monday, Get on Work!')
        case '2':
            print('Tueseday')
        case '3':
            print('Wednessday')
        case '4':
            print('Thursday')
        case '5':
            print('Friday')
        case '6':
            print('Saturday')
        case '7':
            print('Its Weekend!')
        case '0':
            print('Exited')
            break
        case _ :
            print('Invalid Day')



