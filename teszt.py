a = int(input())
b = int(input())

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