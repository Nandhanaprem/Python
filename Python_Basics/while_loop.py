"""
Syntax

while condition:
     statements

"""

'''num=1
number=5
while num<=10:
    print(f"{num} * {number} ={num* number}")
    num=num+1'''

'''
num=int(input("Enter the number : "))
counter=1
while counter<=num:
    print(counter,end=" ")
    counter+=1
'''
'''
num=int(input("Enter the number : "))
counter=fact=1
while counter<=num:
    fact=fact*counter
    counter+=1
print("Factorial of",num,"is :",fact)
'''

while True:
    num1=int(input("Enter the first number :"))
    num2=int(input("Enter the second number : "))
    print("1.Add\n2.Subtract\n3.Multiply\n4.Division")
    choice=int(input("Enter your choice (1,2,3,4) : "))
    if choice==1:
        print(num1+num2)
    elif choice==2:
        print(num1-num2)
    elif choice==3:
        print(num1*num2)
    elif choice==4:
        print(num1/num2)
    else:
        print("Invalid input")
    s=input("Do you wish to continue (y/n)?")
    if s!="y":
        break




