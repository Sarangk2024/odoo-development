import random as rand

def random_number():
    computer_choice=rand.randint(1,100)
    print("Computer generated number :\t",computer_choice)
    return computer_choice

computer_choice=random_number()

i=0
f=1

while i<5:
    user_input=int(input("Enter  a Number Between 1 and 100:\t"))

    if  user_input<0:
        printf("Enter Valid input\t")

    if user_input==computer_choice:
        print("Winner!.")
        f=0
        break
    elif user_input<computer_choice:
        print("Your Guess is Low ,Choose higher than ",user_input)
    else:
        print("Your Guess is High ,Choose Lower than ",user_input)
    i+=1

    if f==1:
        print("You have " ,(5-i) ,"Chnaces left")

if f==1:
    print("You have no more chnaces left!")
