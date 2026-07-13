# 일반4.중복 없는 리스트 만들기
# 중복 값이 있는 리스트를 중복 제거한 뒤 오름차순으로 정렬하여 출력하세요.
# 힌트  sorted(list(set(원본리스트))) 를 활용하세요
def non_duplicate_list(numbers):
    result = sorted(list(set(numbers)))
    return result

numbers = [5, 1, 3, 2, 1, 1, 3, 6]
result = non_duplicate_list(numbers)

print(f"원본 리스트 : {numbers}")
print(f"중복 제거 후 정렬 : {result}")