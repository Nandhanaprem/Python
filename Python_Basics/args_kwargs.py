def add(*args):
    print(args)
    total=0
    for num in args:
        total+=num
    print(total)

add(34,2,2,12,4)

def greet(**kwargs):
    print(kwargs)
    print(f"Hello {kwargs["name"]} You are {kwargs.get("age")} years old")

greet(name="Ebin",age=20,course="Python")