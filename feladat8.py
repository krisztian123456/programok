a=int(input())
b=int(input())
c=int(input())
d=int(input())

if(a>5 and a%2==0):
    if(b>5 and b%2==0):
        if(c>5 and c%2==0):
            if(d>5 and d%2==0):
                print(a+b+c+d)
            else:
                print(a+b+c)
        else:
            if(d>5 and d%2==0):
                print(a+b+d)
            else:
                print(a+b)
    else:
        if(c>5 and c%2==0):
            if(d>5 and d%2==0):
                print(a+c+d)
            else:
                print(a+c)
        else:
            if(d>5 and d%2==0):
                print(a+d)
            else:
                print(a)
else:
    if(b>5 and b%2==0):
        if(c>5 and c%2==0):
            if(d>5 and d%2==0):
                print(b+c+d)
            else:
                print(b+c)
        else:
            if(d>5 and d%2==0):
                print(b+d)
            else:
                print(b)
    else:
        if(b>5 and b%2==0):
            if(d>5 and d%2==0):
                print(c+d)
            else:
                print(c)
        else:
            if(d>5 and d%2==0):
                print(d)
            else:
                print(0)