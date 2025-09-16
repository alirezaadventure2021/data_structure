from binary_tree import binary_tree

def binarify(arr):
    
    stk = arr
    
    for i in range(len(arr)):
        stk[i] = binary_tree(arr[i])
        
    for i  in range(len(stk)):
        if ((2 * i) + 1) < len(stk):
            stk[i].left = stk[(2 * i) + 1]
        if ((2 * i) + 2) < len(stk):
            stk[i].right = stk[(2 * i) + 2]
    
    return stk

def binarify_rucursive(arr , i = 0):
    if i >= len(arr):
        return None
    node = binary_tree(arr[i])
    
    node.left = binarify_rucursive(arr, (2 * i) + 1)
    node.right = binarify_rucursive(arr, (2 * i) + 2)
    
    return node

