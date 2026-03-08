import random

Dicerolling = True

while Dicerolling:
    print(random.randint(1,6))

    playagain = input("do you want to Roll again [y/n]:")

    if playagain == "y":
        continue
    else:
        print("game over")
        break
