arr = [-3,-2,-1,0,1,2,3,10]

#       0  1  2 3 4 5 6  7
#                 lr        
#       4                       

# check if M is the wanted value
# check if the wanted value is bigger or lower than M
# if the value is bigger l = m + 1 else: h = m - 1
# (l + h) // 2
# l + ((r - l) // 2 ) -> THis is due to prevent from integer overwhelming


def search(arr , val):
    l = 0
    r = (len(arr)-1)
    while l <= r :
        m =  l +((r - l) // 2)
        
        if  val == arr[m]:
            return True
        
        elif val > arr[m]:
            l = m + 1
        else:
            r = m-1
         
    return False



arr_2 = [False , False , False, False]
#          0       1       2       3     4      5     6

#                                        l-m-r         


#                                        l      r                

#                                        m                      

# l + ((r - l ) //2)
# if m == True : r = m
# if m == l : return True


def search2(arr):
    l=0
    r=(len(arr)-1)
    while l < r:
        m =l + ((r - l) // 2)
        if arr[m]:
            r = m 
        else:
            l = m + 1
    return l 


print(search2(arr_2))
       
        
        
    
    