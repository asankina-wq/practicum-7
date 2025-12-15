n=float(input())
k=0
n_2=float(input())
while  n_2!=0:
    if n>n_2:
        k = k + 1
    n=n_2
    n_2 = float(input())
print(k)