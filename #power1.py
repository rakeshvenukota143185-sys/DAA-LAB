def power(x,n):
    if(n==0):
        return 1
    temp=power(x,n//2)
    if(n%2==0):
        
     return(temp*temp)
    else:
     return(x*temp*temp)
x,n=2,9
print(power(x,n))