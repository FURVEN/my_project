# 심화4.완전 탐색으로 조합 찾기
# 리스트에서 서로 다른 세 수를 더해 target이 되는 모든 조합을 찾는 프로그램을 작성하세요.
# 힌트  반복문 3개를 중첩해 모든 조합을 확인하세요
def find_trio(nums, target):
    result = []

    for i in range(len(nums)):
        for j in range(i+1, len(nums)):
            for k in range(j+1, len(nums)):

                if nums[i]+nums[j]+nums[k]==target:
                    result.append((nums[i], nums[j], nums[k]))
                
    return result

print(find_trio([2, 7, 4, 1, 5, 6, 9, 3], 12))