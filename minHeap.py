from collections import deque
arr = deque()
arr = [1,2,5,4,9,0,8]

def min_heapify(arr , i , n):
    left = 2 * i + 1
    right = 2 * i + 2
    smallest = i
    
    if left < n and arr[left] < arr[smallest]:
        smallest = left
    if right < n and arr[right] < arr[smallest]:
        smallest = right
    if smallest != i :
        arr[smallest] , arr [i] = arr[i] , arr[smallest]
        min_heapify(arr , smallest , n)


def build_heap(arr):
    n = len(arr)
    for i in range( n//2 -1 ,-1, -1):
        min_heapify(arr , i , n)

print(f"orignal array: {arr}" )
    
build_heap(arr)

print(f"heap array: {arr}")


def push(arr , val):
    arr.append(val)
    i = len(arr) - 1
    while i > 0:
        parent = (i - 1 ) // 2
        if arr[parent] > arr[i]:
            arr[parent] , arr[i] = arr[i] , arr[parent]
            i = parent
        else:
            break

push(arr , 3)

print("pushed '3' :" , arr)

def pop(arr):
    if len(arr) == 0 :
        return None
    if len(arr) == 1 :
        return arr.pop()
    
    root = arr[0]
    arr[0] = arr.pop()
    min_heapify(arr , 0 , len(arr))
    return root

print("pop :" , pop(arr))
print(arr)