# temperature converter
# Celsius --> Fahrenheit
# Fahrenheit --> Celsius
# Celsius --> Kelvin

print('Options -->')
print('1. Celsius --> Fahrenheit')
print('2. Fahrenheit --> Celsius')
print('3. Celsius --> Kelvin')
print('4. To Exit [x]\n')

while True:
    options = input('\nChoose any options -> ').lower()


    if options == 'x':
        print('Closed!')
        break
    
    elif options == '1':
        c = float(input('Enter Value in °C\n==> '))
        cf = (c*9/5) + 32
        print(f'{c}°C is {cf:.2f}°F in Fahrenheit.')

    elif options == '2':
        f = float(input('Enter Value in °F\n==> '))
        fc = (f-32) * 5/9
        print(f'{f}°F is {fc:.2f}°C in Celsius.')

    elif options == '3':
        ck = float(input('Enter Value in °C\n==> '))
        ctok = ck + 273.15
        print(f'{ck}°C is {ctok:.2f}°K in Kelvin.')

    else:
        print('Invalid Arguments.')

