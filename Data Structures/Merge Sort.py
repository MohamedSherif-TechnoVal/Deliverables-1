def merge_sort(arr):
    if len(arr) <= 1:
        return arr
    
    middle = len(arr) // 2
    left_half = arr[:middle]
    right_half = arr[middle:]
    
    left_half = merge_sort(left_half)
    right_half = merge_sort(right_half)
    
    return combine(left_half, right_half)


def combine(left, right):
    output = []
    a = 0
    b = 0
    
    while a < len(left) and b < len(right):
        if left[a] <= right[b]:
            output.append(left[a])
            a += 1
        else:
            output.append(right[b])
            b += 1
    
    while a < len(left):
        output.append(left[a])
        a += 1
    
    while b < len(right):
        output.append(right[b])
        b += 1
    
    return output


print(merge_sort([64, 25, 12, 22, 11]))
print(merge_sort([9, 3, 7, 1, 5, 8]))