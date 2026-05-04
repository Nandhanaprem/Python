numbers=[45,23,5,6,12,9,10]
evens=[k for k in numbers if k%2==0 ]

"""for k in numbers:
    if k%2==0:
        evens.append(k)"""
print(evens)



fruits=["Apple","Orange","Pineapple","Kiwi","Avocado"]
vowels=[f for f in fruits if f[1] in "AEIOUaeiou"]
print(vowels)