
class binary:
    def __init__(self, val , left= None , right=None):
        self.val = val
        self.left = left
        self.right = right
    
    def __str__(self):
        return str(self.val)
    
a = binary(1)
b = binary(2)
c = binary(3)
d = binary(4)
e = binary(5)
f = binary(10)

a.left = b
a.right = e
b.left = c
b.right = d
e.left= f


def preorder_traversal(root):
    # stk = []    
    # node =root
    # stk.append(node)
    # while stk:
    #     node = stk.pop()
    #     print(node)
        
    #     if node.right:
    #         stk.append(node.right)
    #     if node.left:
    #         stk.append(node.left)
    
    if not root:
        return
    print (root)
    preorder_traversal(root.left)
    preorder_traversal(root.right)


def inorder_traversal(node):  

    # if node == None:
    #     return
    # inorder_traversal(node.left)
    # print(node)
    # inorder_traversal(node.right)
    
    stk = []
    stk.append(node)
    # if node.left:
    #    skt.append(node.left)
    # 
    while stk:
        
        if node.left:
            stk.append(node.left)
            node = node.left
            continue
        node = stk.pop()
        print(node)
        if node.right:
            stk.append(node.right)
            node = node.right
            continue
    


        





def postOrder_traversal(node):
    
    if not node:
        return
    postOrder_traversal(node.left)
    postOrder_traversal(node.right)
    print(node)
    
    
def dfs_search(node, val):
    if not node:
        return False
    
    if node.val == val:
        return True
    
    return dfs_search(node.left, val) or dfs_search(node.right, val)



  
        
        
        
    
        