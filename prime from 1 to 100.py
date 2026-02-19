for n in range(2,101):
    c=0
    for i in range(2,n+1):
        if n%i==0:
            c+=2
    if c==2:
        print(n,end=' ')
    
