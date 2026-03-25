import sys
sys.stdout.reconfigure(encoding="utf-8")

# 집합 (set)
# 중복 불가, 순서 없음

my_set = {1,2,3,3,3}
print(my_set)

java = {"유재석", "강호동", "신동엽"}
python = set({"유재석", "박명수"})

# 교집합(java와 python을 모두 할 수 있는 개발자)

print(java & python)
print(java.intersection(python))

# 합집합(java를 할 수 있거나, python을 할 수 있는 개발자)

print(java | python)
print(java.union(python))

# 차집합(java는 할 수 있지만 python은 할 수 없는 개발자)

print(java - python)
print(java.difference(python))

# 집합에 추가

python.add("조세호")
print(python)

# 집합에서 삭제

java.remove("신동엽")
print(java)