import math # الطريقة الاولي لاستيراد الموديول 
import math as m # الطريقة الثانية لاستيراد الموديول ماث
from math import pow
result=m.pow(4,3)
print(int(result))
print(m.pi) #يجلب لي قيمة باي 
import random 
number=random.randint(1,10)
guess=int(input("Enter number between 1,10: "))
if number==guess:
    print("You win")
else:
    print("you loss")
    




