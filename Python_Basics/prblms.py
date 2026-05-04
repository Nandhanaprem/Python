n = 6    #fib
a, b = 0, 1

for i in range(n):
    print(a, end=" ")
    a, b = b, a + b



num = 7

for i in range(2, num):
    if num % i == 0:               #prime
        print("Not Prime")
        break
else:
    print(num,"is prime")    


for num in range(2, 21):
    for i in range(2, num):
        if num % i == 0:      #prime
            break
    else:
        print(num, end=" ")



n = 5
fact = 1

for i in range(1, n+1):             # fact
    fact *= i

print(fact) 
       

num = 1234
rev = 0

while num > 0:            #rever
    digit = num % 10
    rev = rev * 10 + digit
    num //= 10

print(rev)


num = 121
temp = num
rev = 0

while num > 0:
    rev = rev * 10 + num % 10          #palindrome
    num //= 10

if temp == rev:
    print("Palindrome")


num = 123
s = 0

while num > 0:
    s += num % 10        # sym of digitis
    num //= 10

print(s)


num = 12345
count = 0

while num > 0:               #count
    count += 1
    num //= 10

print(count)

num = 5

for i in range(1, 11):
    print(num * i)



# slicing
nums = [10, 20, 30, 40, 50]

print(nums[1:4])



s = "python"
print(s[:])


s = "python"

print(s[::-1])


#pattern * ** **

n = 5                                

for i in range(1, n+1):
    print("*" * i)

"""*****   
****
***
**
*"""
n = 5

for i in range(n, 0, -1):
    print("*" * i)


n = 5

for i in range(1, n+1):
    print(" "*(n-i) + "*"*(2*i-1))


  

n = 5

for i in range(n, 0, -1):
    print(" "*(n-i) + "*"*(2*i-1))

   """ *********
        *******
         *****
           ***
            *    """
    
