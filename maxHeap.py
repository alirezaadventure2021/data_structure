
arr = [2,4,1,5,6,3]

def max_heap(arr , n , i ):
    left = 2 * i  + 1
    right = 2 * i + 2
    greatest = i
    
    if left < n and arr[left] > arr[greatest]:
        greatest = left
    if right < n and arr[right] > arr[greatest]:
        greatest = right
    if greatest != i :
        arr[i] , arr[greatest] = arr[greatest] , arr[i]
        max_heap(arr , n , greatest)


def build_heap(arr):
    n = len(arr)
    for i in range(n // 2 - 1 , -1 , -1 ):
        max_heap(arr , n , i)
        

print(arr)
build_heap(arr)
print(arr)