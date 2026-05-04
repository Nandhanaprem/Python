'''def fact(num):
    if num==1:
        return num
    else:
        return num*fact(num-1)


print(fact(5))'''

def reverse(s):
    if len(s)==0:
        return s
    else:
        print(s[0])
        return reverse(s[1:])+s[0]

print(reverse("python"))