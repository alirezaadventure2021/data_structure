array = [2,4,1,-1,5,3]

# i and j 
# i = arr[1] at first
# 

def insertion(arr):
    
    n = len(arr)
    
    for i in range(1, n):
        for j in range(i , 0 , -1):
            if arr[j] < arr[j-1]:
                arr[j] , arr[j-1] = arr[j-1] , arr[j]
            else:
                break
            
insertion(array)

print(array)