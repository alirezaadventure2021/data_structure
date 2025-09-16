array =[2,4,1,5,2,4,3]



def counting_sort(arr):
    
    maxx = max(arr)
    
    count = [0] * (maxx+1)
    
    for x in arr:
        count[x] +=1
    
    c = 0
    for i in range(len(count)):
 
        for j in range(count[i]):
            arr[c] = i
            c += 1
            
    print(arr)

sorted_arr = sorted(array)
print(sorted_arr)            

tup = [ (1,2) , (3,4), (8,3) , (5,1)]

sorted_tup = sorted(tup , key = lambda t: t[1])

print(sorted_tup)

    