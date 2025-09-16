array = [-1,5,-4,0,2,5,3,2,8]


# i = 1 
# j 

def selection(arr):
    n = len(arr)
    
    for i in range(n):
        m = i
        for j in range( i , n):
            if arr[m] > arr[j]:
                m = j
        arr[i] , arr[m] = arr[m] , arr[i]    
        
selection(array)
print(array)