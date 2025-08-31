import random

print("Hello! Welcome to Number Guessing Game")
print("You have  chances to guess the number")
print("Enter range of your guessing number")
low=int(input("Enter lower bound"))
high=int(input("Enter upper bound "))

print("So,we are about to start our Number Guessing Game in the range",low,"to",high)
target_num=random.randint(low,high)
for i in range (5):
    guess_num=int(input("enter your guess"))
    if(guess_num>target_num):
        print("Try Again! You Guessed Too High")
    elif(guess_num<target_num):
        print("Try Again! You Guessed Too Low")
    else:
        print("Congratulations! You Got the Right Number")
        break
print("\n")
if(guess_num!=target_num):
    print("You have run out of your chances")
    print("The number is",target_num)
