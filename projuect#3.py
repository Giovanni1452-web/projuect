'''Project 3'''

import random

attempet = 5
computer_pick = random.randint(1, 50)

while attempet > 0:
    print("Number Guessing Game!")
    user_guess = int(input(
        f"Guess the number between 1 and 50 You have '{attempet}' attempet \n Guess: "))
    # if not all(0 < secur <= 50 for secur in user):
    #     print("Number must between 1-50")
    #     continue
    if user_guess == computer_pick:
        print("You are Correct!!")
        break
    elif user_guess <= computer_pick:
        attempet -= 1
        print(f"Too low You have '{attempet}' attempet left")
    elif user_guess >= computer_pick:
        attempet -= 1
        print(f"Too High You have '{attempet}' attempet left")
    elif attempet == 0:
        print(f"You have out of attempet the number was '{computer_pick}'.")
        break
print("Game Over!!!")
