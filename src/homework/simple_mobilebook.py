def simple_mobilebook():
    
    mobilebook = {}
    for i in range(3):
        name = input("이름 : ")
        mobile = input("전화번호 : ")
        mobilebook["이름"] = name
        mobilebook["전화번호"] = mobile
        print(f"[이름] {name}, [전화번호] {mobile} 이(가) 저장되었습니다.")
    return mobilebook

mobilebook = simple_mobilebook()
search_name = input("조회하고 싶은 이름 : ")
result_mobile = mobilebook.get(search_name)

if search_name != "":
    print(f"{search_name} : {result_mobile}")
else:
    print("이름이 조회되지 않습니다.")