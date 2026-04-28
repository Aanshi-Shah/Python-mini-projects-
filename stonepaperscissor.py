import random
#1 for Stone    -1 for paper      0 for scissor
computer=random.choice([-1, 0, 1])
print("------- LET'S PLAY STONE - PAPER - SCISSOR --------")

you = input("Enter choice (s for stone, p for paper, sc for scissor): ").lower()
youDict= {"s": 1, "p": -1, "sc": 0}
revDict= {1: "stone", -1: "paper", 0: "scissor"}

me= youDict[you]
print(f"You chose: {revDict[me]} \nComputer chose: {revDict[computer]}")

if(computer == me):
    print("It's a drawww")
else:
    if(computer == -1 and me == 1):
        print("You lose")
    elif(computer == -1 and me == 0):
        print("You winnnn")
    elif(computer == 1 and me == -1):
        print("You winnn")
    elif(computer == 1 and me == 0):
        print("You lose")
    elif(computer == 0 and me == -1):
        print("You lose")
    elif(computer == 0 and me == 1):
        print("You winnn")
    else:
        print("Something went wrong!")