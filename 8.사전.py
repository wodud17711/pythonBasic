import sys
sys.stdout.reconfigure(encoding="utf-8")

cabinet = {3: "유재석", 100: "강호동"}

print(cabinet[3])
print(cabinet[100])

print(cabinet.get(3))

# print(cabinet[5]) 키 값이 없으면 에러

print(cabinet.get(5)) # 키 값이 없으면 None
print(cabinet.get(5, "사용 가능"))
print("hi")

print(3 in cabinet)  # dict 안에 키 값이 있는지
print(5 in cabinet)


cabinet = {"A-5": "유재석", "B-100": "강호동"}
print(cabinet["A-5"])
print(cabinet["B-100"])

cabinet["A-5"] = "신동엽"
cabinet["C-20"] = "탁재훈"

print(cabinet)

del cabinet["A-5"]
print(cabinet)

# key 값 모두 출력
print(cabinet.keys())
# value 값 모두 출력
print(cabinet.values())
# key, value 값 모두 출력
print(cabinet.items())
# 딕셔너리 삭제
cabinet.clear()