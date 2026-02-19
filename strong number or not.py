n=int(input())
temp=n
s=0
while n>0:
    d=n%10
    fact=1
    for i in range(1,d+1):
        fact=fact*i
    s=s+fact
    n=n//10
if s==temp:
    print("Strong Number")
else:
    print("Not")
