'''n=int(input("Enter the number : "))
starting=2
ending=45
for num in range(1,11):
    if num%7==0:
        print(num)'''

'''num=int(input("Enter the number : "))
start=int(input("Enter the first number : "))
ending=int(input("Enter the second number : "))
for k in range(start,ending+1):
    if k%num==0:
        print(k)


'''
'''
num=int(input("Enter the number : "))
fact=1
for n in range(1,num+1):
    fact=fact*n
print(fact)
'''
'''c=["Apple","Orange","avocado","Pineapple"]
for fruit in c:
    if fruit[0] in "AEIOUaeiou":
        print(fruit)
'''
'''count=10
first,second=0,1
for k in range(count):
    print(first,end=" ")
    third = first + second
    first,second=second,third'''

'''numbers=list(range(1,11))
total=0
for n in numbers:
    total=total+n
print("Sum of list numbers: ",total)
'''

'''course="Python"
reversed_string=""
for k in course:
    reversed_string=k+reversed_string
print(reversed_string)'''

for num in range(1,11):
    if num==5:
        break
    print(num,end=" ")
else:
    print("\nLoop completed")

