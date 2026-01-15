import random

secret_number = random.randint(1, 100)

attempts = 5  

while attempts > 0:
    guess = int(input("Guess the number (between 1 and 100): "))
    
    attempts -= 1
    
    if guess == secret_number:
        print("YOU WON! 🎉")
        break
    elif guess < secret_number:
        print("Too low!")
    else:
        print("Too high!")
    
    print(f"Attempts left: {attempts}")

else:
    print(f"YOU LOST! The number was {secret_number}.")