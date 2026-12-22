import random as rand

def random_number():
    computer_choice=str(rand.randint(1000,9999))
    print("Computer generated number :\t",computer_choice)
    return computer_choice

computer_choice=random_number()



while True:

    rabbit=0
    tortoise=0
    rabbit_list=[]

    user_input=input("Enter 4 digit number:\t")

    length=len(user_input)

    if not user_input.isdigit() or length !=4:
        print("Invalid Input!\n")
        continue
    
    else:
        for i in range(4):
            if user_input[i]==computer_choice[i]:
                rabbit_list.append(user_input[i])
                rabbit+=1
                
        for i in range(4):
            if user_input[i] in computer_choice and user_input[i]!=computer_choice[i] and user_input[i] not in rabbit_list:
                tortoise+=1                    

        # print(rb)

        if rabbit==4:
            print("WINNER")
            choice=input("Do you want to continue[Y/N].?\t")
            if choice.upper()=="Y":
                computer_choice=random_number()
                continue
            else:
                break
        if rabbit >=0 and rabbit!=4:
            print("You got ", rabbit ,"rabbits\n")
        if tortoise>=0:
            print("You got ", tortoise ,"tortoise\n")