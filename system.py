name=input("Enter your name:")
# start progect
print("Hello,"+name)
print("The programme1:calculator")
print("The programme2:Your CV")
print("The programme3:لعبة حجرة ورقة مقص")
print("The programme4:To-do List")
print("The programme5: Computer VS Player1")
print("The programme6:Support")
# calculator
answer=input("Enter 1 or 2 or 3 or 4 or 5 or 6: ")
if answer=="1":
    print("Welcome:"+name+"To The Calculator")
    print("+,-,*,/,//,**")
    print("// هذة تعطيك الناتج رقم صحيح")
    print("/ هذة تعطيك الناتج رقم عشري")
    answer=input("Enter your answer:")
    if answer=="+":
        num1=int(input("Enter the first number:"))
        num2=int(input("Enter the second number:"))
        print("answer:",+num1+num2)
        print("Thank you"","+name)
    elif answer=="-":
        num1=int(input("Enter the first number:"))
        num2=int(input("Enter the second number:"))
        print("answer:",+num1-num2)
        print("Thank you,"+name)
    elif answer=="*":
        num1=int(input("Enter the first number:"))
        num2=int(input("Enter the second number:"))
        print("answer:",num1*num2)
        print("Thank you,"+name)
    elif answer=="//":
        num1=int(input("Enter the first number:"))
        num2=int(input("Enter the second number:"))
        print("answer:",num1//num2)
        print("Thank you,"+name)
    elif answer=="/":
        num1=int(input("Enter the first number:"))
        num2=int(input("Enter the second number:"))
        print("answer:",num1/num2)
        print("Thank you,"+name)
    elif answer=="**":
        num1=int(input("Enter the first number:"))
        num2=int(input("Enter the second number:"))
        print("answer:",num1**num2)
        print("Thank you,"+name)
    else:
        print("Not found")
        import sys
        sys.exit()
# PROGRAMME CV
if answer=="2":
    print("Welcome,"+name+" to the your CV")
    # get data from user
    age=input("Enter your age:")
    Full_name=input("Enter your Full Name:")
    address=input("Enter your address:")
    the_phone_number=input("Enter your the Phone Number: ")
    skills=input("Enter your skills:")
    work=input("أدخل خبرتك العملية:")
    work2=input("أدخل انجازاتك:")
    print("My Personality information")
    print("NAME:"+name)
    print("Full NAME:"+ Full_name)
    print("My address:"+address)
    print("Age:"+age)
    print("My Work experience:"+work+","+work2)
    print("My skills:"+skills)
    print("Thank you,"+name)
# start game
elif answer=="3":
    player1=input("Enter name first player:")
    print("Hello,"+player1)
    print("Welcome,"+player1+",to the game")
    game = ["ورقة,مقص , حجرة "]
    print(game)
    answer1 = input("أختر حجرة او ورقة او مقص :")
    player2=input('Enter name second player:')
    print("Hello,"+player2)
    print("Welcome," + player2 + ",to the game")
    game = ["ورقة,مقص , حجرة "]
    print(game)
    answer2 = input("أختر حجرة او ورقة او مقص :")
    if answer1=="حجرة" and answer2=="مقص":
        print(player1,"is winner")


        
        
elif answer=="5":
    import random
    computer=random.randint(1,100)
    number=int(input("Enter number between 1:100 :"))
    if computer==number:
        print("your wineer")
    elif computer!=number:
        print("your loser")

        

    

