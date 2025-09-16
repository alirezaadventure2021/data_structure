array = [-1,2,4,2,6,4,8,4,0,-2]

def merg_sort(arr):
    n = len(arr)
    if n == 1:return arr
    m = n //2
    L = arr[:m]
    R = arr[m:]
    
    L = merg_sort(L)
    R = merg_sort(R)
    
    l , r = 0 , 0
    sorted_array = [0] * n
    i = 0
    
    while l < len(L) and r < len(R):
        if L[l] < R[r]:
            sorted_array[i] = L[l]
            print(sorted_array)
            l +=1
        else:
            sorted_array[i] = R[r]
            print(sorted_array)
            r +=1
        i += 1
        
    while l < len(L) : 
        sorted_array[i] = L[l]
        print(sorted_array)
        l+=1
        i+=1
    
    while r < len(R):
        sorted_array[i] = R[r]
        print(sorted_array)
        r+=1
        i+=1
    
    return sorted_array
    
print(merg_sort(array))




