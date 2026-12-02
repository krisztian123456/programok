n=int(input())
S=1
for oszto in range(1,n):
    if(n%oszto==0 and n%2!=0):
        S=S*oszto
print(S)