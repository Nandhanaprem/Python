'''s=input("Enter the string : ")
word_count={}

for ch in s:
    if ch in word_count:
        word_count[ch]=word_count[ch]+1
    else:
        word_count[ch]=1
    print(word_count)

for k in word_count:
    print(f"{k} = {word_count[k]}")'''

# Prime number
'''num=int(input("Enter the number : "))

is_prime=True
for n in range(2,num):
    if num%n==0:
        is_prime=False
        break
if is_prime:
    print(num,"is prime number")
else:
    print(num, "is not prime number")'''

count=int(input("How many elements you wish to enter : "))
numbers=[]
for _ in range(count):
    num=int(input("Enter the number : "))
    numbers=numbers+[num]

for num in numbers:
    is_prime = True
    for n in range(2, int(num//2)+1):
        if num % n == 0:
            is_prime = False
            break
    if is_prime:
        print(num,end=" ")
