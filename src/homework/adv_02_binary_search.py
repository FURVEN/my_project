# 심화2.이진 탐색 구현하기
# 정렬된 리스트에서 값을 찾는 binary_search()를 작성하고, 탐색에 걸린 비교 횟수도 출력하세요.
# 힌트  mid 값과 비교해 범위를 절반씩 줄여나가세요
def binary_search(arr, target):
    low, high = 0, len(arr)-1
    count = 0

    while low <= high:
        mid = (low + high) // 2
        count = count + 1

        if arr[mid] == target:
            return mid, count
        elif arr[mid] < target:
            low = mid + 1
        else:
            high = mid - 1
    return -1, count

arr = [1, 10, 2, 5, 4, 3, 8, 7]
target = int(input("찾을 숫자를 입력하세요 : "))

index, count = binary_search(arr, target)

if index != -1:
    print(f"{target}은(는) {index}번 위치에 있습니다.")
else:
    print(f"{target}을(를) 찾지 못했습니다.")
print(f"비교 횟수 : {count}회")