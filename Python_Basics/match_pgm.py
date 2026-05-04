num1=int(input("Enter the first number :"))
num2=int(input("Enter the second number : "))
print("1.Add\n2.Subtract\n3.Multiply\n4.Division")
choice=int(input("Enter your choice (1,2,3,4) : "))
match choice:
    case 1:
        print(num1+num2)
    case 2:
        print(num1-num2)
    case 3:
        print(num1*num2)
    case 4:
        print(num1/num2)
    case __:
        print("Invalid input")