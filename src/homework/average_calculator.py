def average_calculator() :

    list = []
    for i in range(5):
        number = int(input(f"{i+1}번째 숫자를 입력하세요 : "))
        list.append(number)
    total = sum(list)
    avg = total / len(list)
    return total, avg

total, avg = average_calculator()
print(f"합계 : {total}, 평균 : {avg:.2f}")