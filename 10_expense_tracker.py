
expenses = []

while True:
    
    print('==== main menu ====')
    print("1. Add Expenses")
    print("2. View Expenses")
    print("3. Exit")
    
    user_choice = input('Enter your choice: ')
    if user_choice == '1':
        print('==== Add Expenses ====')
        category = input('Enter the type: ')
        amount = input('Enter the amount: ')
        date = input('Enter the date: ')
        
        if int(amount) <=0:
            print('Amount cannot be 0 or negative. Try again.')
        elif len(category) == 0:
            print('Category cannot be empty. Try again.')
        else:
            expense = {
                "category": category,
                "amount": amount,
                "date": date
            }
            
        expenses.append(expense)
    elif user_choice == '2':
        expense_num = 1
        for each_expense in expenses:
            print('------------- All Expenses -------------')
            print(f'{expense_num} ====\nCategory: {each_expense['category']}\nAmount: {each_expense['amount']}\nDate: {each_expense['date']}')
            
            expense_num+=1
            
    elif user_choice == '3':
        print('Thanks for using.')
        break
    else:
        print('Choose a valid argument.')