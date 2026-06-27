import random

you_score = 0
computer_score = 0
tie_score = 0

while True:
    choices = ["snake","water", "gun"]
    you=str(input("Enter your choice (snake, water, gun): ")).lower()
    computer_choice=random.choice(choices)
    print("Computer chose:", computer_choice)
    if you not in choices:
        print("Invalid choice! Please choose snake, water, or gun.")
    elif you == computer_choice:
        print("It's a tie!")
        tie_score+=1
    elif(you=="snake" and computer_choice=="water") or \
    (you=="water" and computer_choice=="gun") or \
    (you=="gun" and computer_choice=="snake"):
        print("You win!")
        you_score+=1
    else:
        print("Computer wins!")
        computer_score+=1

    play_again = input("Do you want to play again? (yes/no): ").lower()
    if play_again != "yes":
        break   

print("Final Scores:")
print("You:", you_score)
print("Computer:", computer_score)
print("Ties:", tie_score)

if you_score > computer_score:
    print("Congratulations! You are the overall winner!")
elif computer_score > you_score:
    print("Computer is the overall winner! Better luck next time.")
else:
    print("It's an overall tie!")



    