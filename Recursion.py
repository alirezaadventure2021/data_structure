
def fibonachi(n):
    if n==0:
        return 0 
    elif n==1:
        return 1
    else:
        return fibonachi(n-1) + fibonachi(n-2)



def fibo(n):
    #  a = 0 and b = 1
    # stk=[]
    # stk.append(a) & stk.append(b)
    # for i in range (3,n):
    #     c = a + b 
    #     stk.append(c)
    #     a = b
    #     b = c
    if n == 0 :return 0
    if n == 1 : return 1
    a = 0
    b = 1
    stk = []
    stk.append(a)
    stk.append(b)
    
    for i in range (100):
        c = a + b
        stk.append(c)
        a = b
        b = c
    return stk

print(fibo(5))
