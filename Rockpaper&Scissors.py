import random

options = ["rock", "paper", "scissors"]
try: 
    no_of_rounds = int(input("Best of (give a number): "))



    wins = 0   

    for round in range(no_of_rounds):   
        user = input("Enter rock, paper, or scissors: ").lower()
    
        if user not in options:
            print("Wrong input write rock, paper or scissors!")
            continue
    
        computer = random.choice(options)
        print("Computer chose:", computer)
    
        if user == computer:
            print("You win this round!")
            wins += 1
        else:
            print("You lose this round!")

    print(f"\nYou won {wins} out of {no_of_rounds} rounds.")

except Exception as e:
    print(e, "Run the program again!") 