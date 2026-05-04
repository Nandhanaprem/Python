a=10


def fun():
    global a
    a=a+12
    print(a)


def sub():
    global a
    a-=1
    print(a)

fun()
sub()

print(a)