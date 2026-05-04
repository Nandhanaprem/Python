"""
Syntax


if condition:
    statement

"""
'''
age=int(input("Enter your age : "))
nationality=input("Enter your nationality : ")
if age>=18 and nationality=="Indian":
    print("Eligible to vote")
else:
    print("Not eligible to vote")

'''    
'''mark=int(input("Enter your mark : "))

print("Pass" if mark>50 else "Fail")'''
'''
age=int(input("Enter your age : "))
is_member=False
if age>=60:
    print("Applying discount..")
    if is_member:
        print("Congrats,you got 30% membership discount")
    else:
        print("Eligible for 20% senior citizen discount")

else:
    print("Not eligible for senior citizen discount")
'''   

'''num1=int(input("Enter the first number :"))
num2=int(input("Enter the second number : "))
print("1.Add\n2.Subtract\n3.Muliply\n4.Divison")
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
'''
mark=int(input("Enter your mark : "))
if mark>=50:
    print("pass")
    if mark>=95:
        print("Congrats, You got A+")
    elif mark>=90:
        print("A grade")
    elif mark>=80:
        print("B grade")
    elif mark>=70:
        print("C grade")
    elif mark>=60:
        print("D grade")
else:
    print("Fail,better try next time")
