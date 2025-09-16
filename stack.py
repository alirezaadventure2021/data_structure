stk = []

stk.append(1)
stk.append(2)
stk.append(3)
stk.append(4)

delete = stk.pop()

def pop_out(stack):
    while stack:
        print(stack.pop())
    
pop_out(stk)


