# 일반1.평균 점수 구하기
# 시험 점수 5개를 리스트에 저장하고, 합계와 평균을 구해 소수점 둘째 자리까지 출력하세요.
# 힌트  sum(list) 과 len(list) 을 함께 사용하세요
def average_calculator() :

    scores = []
    for i in range(5):
        score = int(input(f"{i+1}번째 숫자를 입력하세요 : "))
        scores.append(score)
    total = sum(scores)
    avg = total / len(scores)
    return total, avg

total, avg = average_calculator()
print(f"합계 : {total}, 평균 : {avg:.2f}")