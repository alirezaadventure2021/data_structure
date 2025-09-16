# this is some comment to check the git - commit

from make_binary_tree import binarify
from make_binary_tree import binarify_rucursive

arr = [2 , -10 , -7 , 5 , 3 , 10 , 2 , 8 , 5 , 2 , 7 , -1 , 4 , 9 , 1]

import heapq
heapq.heapify(arr)

heapq.heappush(arr, 4)

print(heapq.heappop(arr))

# time : O( log n ) , space O( n )
def heapSort(arr):
    heapq.heapify(arr)
    l = len(arr)
    new_list = [0] * l
    
    for i in range(l):
        new_list[i] = heapq.heappop(arr)
    
    return new_list

# print(heapSort([1,42,41,5,3,5,7,3]))


# Max Heap
print(arr)

def max_heap(arr):
    l = len(arr)
    max = [0] * l
    for i in range(l):
        max[i] = -arr[i]
    heapq.heapify(max)
    return  max
    
    
print(max_heap(arr))