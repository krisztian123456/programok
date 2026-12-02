n=int(input())
S=True
for oszto in range(1, n):
    if n%oszto==0:
        S=False

if(S==True):
    print("a szam prim")
else:
    print("a szam nem prim")