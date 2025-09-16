
class singleList:
    def __init__(self, val, next=None):
        self.val = val
        self.next = next
    
    def __str__(self):
        return str(self.val)

head = singleList(5)        
A = singleList(4)
B = singleList(3)
C = singleList(2)

head.next = A
A.next  = B
B.next = C

def display(head):
    curr = head
    while curr:
        print(curr.val)
        curr = curr.next


def recursion_display(head):
    curr = head
    if not curr:
        return
    recursion_display(curr.next)
    print(curr.val)

recursion_display(head)

