a = int(input())
b = int(input())

if(a>0 and b>0):
    if(a%2==0):
        if(b%2==0):
            print(a+b)
        else:
            print(a)
    else:
        if(b%2==0):
            print(b)
        else:
            print("0")
else:
    print("0")