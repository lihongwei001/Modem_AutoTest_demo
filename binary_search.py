#定义函数
def binary_search(arr,target):
    left = 0
    right = len(arr)-1
    while left<=right:
        mid = (left+right)//2
        if arr[mid] == target:
            return mid
        elif arr[mid]<target:
            left = mid+1
        else:
            right = mid-1
    return -1
# if __name__ == '__main__':
#     arr = [1,12,23,34,45,56,67,78,89]
#     target = 0
#     print(binary_search(arr,target))
