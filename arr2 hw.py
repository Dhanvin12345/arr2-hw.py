def reverse_array(arr):
    left = 0
    right = len(arr) - 1

    while left < right:
        arr[left], arr[right] = arr[right], arr[left]
        left += 1
        right -= 1
    return arr

def reverse_groups(arr, k):
    for i in range(0, len(arr), k):
        arr[i:i+k] = arr[i:i+k][::-1]
    return arr

def left_rotate_one(arr):
    first = arr[0]
    for i in range(len(arr) - 1):
        arr[i] = arr[i + 1]
    arr[-1] = first
    return arr

def left_rotate_n(arr, n):
    n = n % len(arr)
    return arr[n:] + arr[:n]

def find_leaders(arr):
    leaders = []
    maximum = float('-inf')
    for i in range(len(arr) - 1, -1, -1):
        if arr[i] >= maximum:
            leaders.append(arr[i])
            maximum = arr[i]
    return leaders[::-1]
    
scores = [10, 20, 30, 40, 50]

print("Original Array:", scores)
print("Reversed Array:", reverse_array(scores.copy()))
print("Reverse in Groups:", reverse_groups(scores.copy(), 2))
print("Left Rotation by 1:", left_rotate_one(scores.copy()))
print("Left Rotation by 2:", left_rotate_n(scores.copy(), 2))
print("Leaders in Array:", find_leaders(scores))