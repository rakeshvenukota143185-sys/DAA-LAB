def karatsuba(X,Y):
    if(X<10 or Y<10):
        return X*Y
    n=max(len(str(X)),len(str(Y)))
    m=n//2

    a=X//(10**m)
    b=X%(10**m)

    c=Y//(10**m)
    d=Y%(10**m)

    ac=karatsuba(a, c)
    bd=karatsuba(b, d)
    abcd=karatsuba(a + b,c + d)- ac- bd
    return (ac*(10**(2*m))+bd+(abcd*(10**m)))

X=1234
Y=5678
result = (karatsuba(X,Y))
print(result)
