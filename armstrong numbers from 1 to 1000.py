for i in range(1,1001):
    original=i
    power=len(str(i))
    total=0
    temp=i
    while temp>0:
        d=temp%10
        total+=d**power
        temp=temp//10
    if total==original:
        print(i,end=" ")
