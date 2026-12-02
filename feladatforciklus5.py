n=int(input())
N2=0
S=0
for i in range(n):
    x=int(input())
    if x%2==0:
        S=S+x
        N2=N2+1
print(S/N2)