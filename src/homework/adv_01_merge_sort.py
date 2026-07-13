# 심화1.병합 정렬 구현하기
# merge_sort() 함수를 완성해서 [9, 1, 5, 3, 7] 을 정렬해보세요.
# 힌트  반으로 나눈 뒤 merge() 함수로 두 리스트를 합치세요
def merge(left, right):
    result = []

    # 두 리스트에 숫자가 남아 있는 동안 반복
    while left and right:
        # 각 리스트의 첫 번째 숫자를 비교
        if left[0] <= right[0]:
            result.append(left.pop(0))
        else:
            result.append(right.pop(0))

    # 한쪽 리스트에 남은 숫자를 모두 추가
    result += left
    result += right
    return result

def merge_sort(arr):
    if len(arr) <= 1:
        return arr
    mid = len(arr) // 2
    left = merge_sort(arr[:mid])
    right = merge_sort(arr[mid:])
    return merge(left, right)

print(merge_sort([9, 1, 5, 3, 7]))