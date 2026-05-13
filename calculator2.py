print("Hello new user")
name=input("Enter your name:")
print("Hello:"+name)
age=input("Enter your age:")
print("Your age:"+age)
country=input("Enter the name of your country:")
print("Your from:"+country)
value=["+","-","//","*","**","/"]
print(value)
answer=(input("Enter your answer:"))
if answer=="+":
    num1=int(input("Enter thr first number :"))
    num2=int(input("Enter the second number :"))
    print(num1+num2)
elif answer=="-":
    num1=int(input("Enter thr first number:"))
    num2=int(input("Enter the second number:"))
    print(num1-num2)
elif answer=="//":
    num1=int(input("Enter thr first number:"))
    num2=int(input("Enter the second number:"))
    print(num1//num2)
elif answer=="*":
    num1=int(input("Enter thr first number:"))
    num2=int(input("Enter the second number:"))
    print(num1*num2)
elif answer=="**":
    num1=int(input('Enter the first number:'))
    num2=int(input("Enter the second number:"))
    print(num1**num2)
elif answer=="/":
    num1=int(input("Enter the first number:"))
    num2=int(input("Enter the second number:"))
    print(num1/num2)
   
