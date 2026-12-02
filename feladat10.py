a=int(input())
b=int(input())
c=int(input())

if(a%2==0) and (a>9 and a<100):
    if(b%2==0) and (b>9 and b<100):
         if(c%2==0) and (c>9 and c<100):
            print(a*b*c)
        else:
            print(a*b)
    else:
        if(c%2==0) and (c>9 and c<100):
            print(a*c)
        else:
            print(a)
else:
    if(b%2==0) and (b>9 and b<100):
        if(c%2==0) and (c>9 and c<100):
            print(b*c)
        else:
            print(b)
    else:
        if(c%2==0) and (c>9 and c<100):
            print(c)
        else:
            print(0)