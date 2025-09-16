class doublyList:
    def __init__(self,val ,next=None ,prev=None):
        self.val = val
        self.next = next
        self.prev = prev
    def __str__(self):
        return str(self.val)

head = tail = doublyList(1)

def add_to_last(val, head, tail):
    new_node = doublyList(val,prev=tail)
    
    tail.next = new_node
    
    
    return head, new_node
    
head, tail = add_to_last(2 ,head ,tail)
head, tail = add_to_last(3 ,head ,tail)
head, tail = add_to_last(4 ,head ,tail)
head, tail = add_to_last(5 ,head ,tail)

def display(head):
    curr = head
    elemenet = []
    while curr:
        elemenet.append(str(curr.val))
        curr = curr.next
    print("<->".join(elemenet))
    
    
def recursion_display(head):
    if not head:
        return
    print(head.val)
    recursion_display(head.next)
    
    

recursion_display(head)