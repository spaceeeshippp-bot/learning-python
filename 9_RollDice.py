# DICE GAME
import random
print('========== ROLL THE DICE ==========')
players = ['SpiderMan', 'Thor', 'IronMan', 'Krish']
player_turn = 0

def rolDice():
    global player_turn
    try:
        while True:
            dice= random.randint(1, 6)
            print(f'\n{players[player_turn]} Roll The Dice.')
            roll_dice= int(input('Enter [1] To Roll --> '))
            
            if roll_dice:
                 print(f'=== {players[player_turn]} Rolled : {dice}')
            player_turn += 1
            
    except IndexError:
        print('The Game Ends. Bye!')
rolDice()

           
            