# 일반3.숫자 맞추기 게임
# 정답 숫자(예: 7)를 정해두고, 맞힐 때까지 입력받아 “더 큰 수/작은 수” 힌트를 출력하세요.
# 힌트  while True: 안에서 맞으면 break 하세요
import random

def guess_number():
#    answer = 7
    answer = random.randint(1, 10) # 랜덤 숫자 입력

    while True:
        number = int(input("숫자를 입력하세요 : "))

        if number < answer:
            print("더 큰 수를 입력하세요.")
        elif number > answer:
            print("더 작은 수를 입력하세요.")
        else:
            print("정답입니다.")
            break

guess_number()