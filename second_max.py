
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
        
print(second_max([3, 7, 9]))       # 7
print(second_max([-5, -2, -10]))   # -5
print(second_max([9, 9, 7]))       # 7
print(second_max([4, 4, 4]))       # None