# 일반2.간단한 연락처부
# 딕셔너리로 이름:전화번호 3명을 저장하고, 이름을 입력받아 전화번호를 조회하세요.
# 힌트  get() 을 쓰면 없는 이름도 안전하게 처리돼요
def simple_mobilebook():
    
    mobilebook = {}
    for i in range(3):
        name = input("이름 : ")
        mobile = input("전화번호 : ")
        mobilebook[name] = mobile
        print(f"[이름] {name}, [전화번호] {mobile} 이(가) 저장되었습니다.")
    return mobilebook

mobilebook = simple_mobilebook()
search_name = input("조회하고 싶은 이름 : ")
result_mobile = mobilebook.get(search_name)

if result_mobile != None:
    print(f"{search_name} : {result_mobile}")
else:
    print("이름이 조회되지 않습니다.")