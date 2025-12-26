import random

options = ('Rock', 'Paper','Scissors')

playing = True

while playing:

    player = None
    computer = random.choice(options)

    while player not in options:
        player = input("Enter a choice, either Rock, Paper, or Scissors: ").title().strip()

    print(f"Player: >>{player}<<")
    print(f"A.I:    >>{computer}<<")

    if player == computer:
        print("Its a tie !")

    elif player == 'Paper' and computer =='Rock':
        print("You win ! ")

    elif player == 'Rock' and computer =='Scissors':
        print("You win ! ")

    elif player == 'Scissors' and computer == 'Paper':
        print("You win ! ")

    else:
        print("You Lose !")

    if not input("Do you want to continue playing (y/n): ").lower() == 'y':
        playing = False
print("Thanks for playing !")
