def strong(n):
    s=0
    temp=n
    while n>0:
        d=n%10
    for i in range(1,d+1):
        fact=1
        fact=fact*i
    s=s+fact
    n=n//10
    if s==temp:
         print("Strong")
    else:
        print("Not")
n=int(input())
strong(n)

    
