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

from collections import deque

def bfs(node):
    # que = deque()
    # que.append(node)
    # while que:
    #     node = que.popleft()
    #     if node.left:
    #         que.append(node.left)
    #     if node.right:
    #         que.append(node.right)
    #     print(node)
    
    if not node:
        return
    print(node)
    bfs(node.left)
    
bfs(a)