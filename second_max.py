
a = [3, 7, 9]
def second_max(arr):
    max1 = None
    max2 = None
    for num in arr:
        if  max1 is None or num > max1 :
            max2 = max1
            max1 = num
        elif (max2 is None or num > max2 ) and num < max1:
            max2 = num
    return max2
        
print(second_max([3, 7, 9]))      
print(second_max([-5, -2, -10]))   
print(second_max([9, 9, 7]))       
print(second_max([4, 4, 4])) 
     
a = [-2, 1, -3, 4, -1, 2, 1, -5, 4]
def max_subarray_sum(arr):
    max_sum = arr[0]
    current_sum = arr[0]
    
    for num in arr[1:]:
        current_sum = max(num, current_sum + num)
        max_sum = max(max_sum, current_sum)
    
    return max_sum

print(max_subarray_sum(a)) 