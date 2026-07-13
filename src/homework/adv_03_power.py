# 심화3.재귀로 거듭제곱 구하기
# 반복문 없이 재귀만으로 x의 n제곱(power(x, n))을 계산하는 함수를 작성하세요.
# 힌트  power(x,n) = x * power(x,n-1), 종료조건은 n==0
def power(x, n):
    if n == 0:
        return 1
    
    return x * power(x, n-1)
    
x = int(input("밑 숫자 x를 입력하세요: "))
n = int(input("지수 n을 입력하세요: "))
result = power(x, n)

print(f"{x}의 {n}제곱은 {result}입니다.")