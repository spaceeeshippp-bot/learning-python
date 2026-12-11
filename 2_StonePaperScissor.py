import random
import time

opponents = ["Spiderman", "Batman", "Thor", "Thanos", "Rahulwa"]

# print(opponent)

user_name = input("Please Enter you name > ")
while True:

    print("\nOPTIONS =>")
    print("[1] For Stone.")
    print("[2] For Paper.")
    print("[3] For Scissors.")
    print("[4] For Exit!")

    opponent = random.choice(opponents)
    bot = random.randint(1, 3)
    if bot:
        print(f'\n[ {opponent} Selecting... ]')
        time.sleep(1)
        print(f'{opponent} is Ready!')

    user = int(input("\nYour Turn > "))
    if user == 4:
        print("Darpok!")
        break
    elif user == bot:
        print(f"Draw! {user_name} = {opponent}" if user_name else "Draw!")
        # print(f"Both choosing same? means {user_name} is {opponent}!")
        # print("Just Joking! it was Draw")
    elif user==1 and bot==2:
        print(f"{opponent} Won!")
    elif user==1 and bot==3:
        if user_name:
            print(f"{user_name} beats {opponent}")
            print(f"[ WON! ] Wow {user_name}, you are mindblowing.")
        else:
            print(f"[ WON! ] Wow you are mindblowing.")
    else:
        print(f"{user_name} beats {opponent}")
        print(f"[ WON! ] {user_name}, Wow you are mindblowing.")
