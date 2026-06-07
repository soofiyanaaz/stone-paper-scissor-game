import random
print ("Welcome to the Game")
choices = ["rock","paper","scissor"]

user = input("Enter rock, paper or scissor: ").lower()
computer = random.choice(choices)
print ("computer:",computer)

#Tie case
if user == computer:
    print("it's a tie")


#you winning cases

elif user =="rock" and computer =="scissor":
    print("you win")
elif user =="paper" and computer =="rock":
    print("you win")
elif user =="scissor" and computer == "paper":
    print("you win")

# computer winning cases

elif computer =="rock" and user =="scissor":
    print("computer wins")

elif computer =="paper" and user =="rock":
    print("computer wins")

elif computer =="scissor" and user =="paper":
    print("computer wins")
#invalid input
else:
     print("khelna bhi nhi ata?")

