
class binary_tree:
    def __init__(self , val, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right
    
    def __str__(self):
        return str(self.val)


A = binary_tree(5)
B = binary_tree(1)
C = binary_tree(-1)
D = binary_tree(3)
E = binary_tree(8)
F = binary_tree(7)
G = binary_tree(10)

A.left = B
A.right = E

B.left = C
B.right = D

E.left = F
E.right = G

def inOrder_traverse(node):
    if not node: return
    inOrder_traverse(node.left)
    print(node)
    inOrder_traverse(node.right)

def inOrder_Traverse_return(node):
    if not node: 
        return []
    return inOrder_Traverse_return(node.left) + [node.val] + inOrder_Traverse_return(node.right)
    
print(inOrder_Traverse_return(A))

def binary_search_tree(node , target):
    if not node:
        return False
    if target == node.val:
        return True
    if target < node.val:
        return binary_search_tree(node.left , target)
    else:
        return binary_search_tree(node.right , target)
    
print(binary_search_tree(A ,10))


print ([1] + [2] + [3])
