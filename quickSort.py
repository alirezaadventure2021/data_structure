array = [2,4,1,-4,-3,6,1,8,3]

def quick_sort(arr):
    n = len(arr)
    
    if n <= 1 :
        return arr
   
    pivot = arr[n-1]
    
    R = [ x for x in arr[:-1] if x > pivot]
    L = [ x for x in arr[:-1] if x <= pivot]
   
    
    R = quick_sort(R)
    L = quick_sort(L)
    
    return L + [pivot] + R

print(quick_sort(array))