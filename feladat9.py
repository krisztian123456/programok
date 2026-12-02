a=int(input())
b=int(input())
c=int(input())
d=int(input())

if(a%3==0) or (a%5==0):
    if(b%3==0) or (b%5==0):
        if(c%3==0) or (c%5==0):
            if(d%3==0) or (d%5==0):
                print(4)
            else:
                print(3)
        else:
            if(d%3==0) or (d%5==0):
                print(3)
            else:
                print(2)
    else:
        if(c%3==0) or (c%5==0):
            if(d%3==0) or (d%5==0):
                print(3)
            else:
                print(2)
        else:
            if(d%3==0) or (d%5==0):
                print(2)
            else:
                print(1)
else:
    if(b%3==0) or (b%5==0):
        if(c%3==0) or (c%5==0):
            if(d%3==0) or (d%5==0):
                print(3)
            else:
                print(2)
        else:
            if(d%3==0) or (d%5==0):
                print(2)
            else:
                print(1)
    else:
        if(b%3==0) or (b%5==0):