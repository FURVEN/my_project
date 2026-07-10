def linear_search(arr, target):
    for i in arr:
        if arr[i] == target:
            return i
        return -1
print(linear_search([1,4,5,3,2,7],9))