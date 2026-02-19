n=int(input())
num=n
power=len(str(n))
total=0
while n>0:
    d=n%10
    total+=d**power
    n=n//10
if total==num:
    print("Armstrong")
else:
    print("Not")
