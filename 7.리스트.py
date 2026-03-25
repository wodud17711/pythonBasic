# 리스트  []

# 지하철 칸별로 10명 ,20명 ,30명

subway1 = 10
subway2 = 20
subway3 = 30

subway = [10, 20, 30]

print(subway)

import sys
sys.stdout.reconfigure(encoding="utf-8")

subway = ["아이린", "한고은", "장원영"]
print(subway)

# 한고은이 몇 번째 칸에 타고 있는가?

print(subway.index("한고은"))

# 카리나가 다음 정류장에서 다음칸에 탄다

subway.append("카리나")
print(subway)

# 안유진이 아이린과 한고은 사이에 탄다

subway.insert(1, "안유진")
print(subway)

# 지하철에 있는 사람을 한명씩 뒤에서 꺼낸다

print(subway.pop())
print(subway)

print(subway.pop())
print(subway)

print(subway.pop())
print(subway)

# 같은 이름의 사람이 몇 명 있는지 확인

subway.append("안유진")
print(subway)
print(subway.count("안유진"))


# 리스트 정렬

num_list = [5,2,4,3,1]
num_list.sort()
print(num_list)

# 순서 뒤집기

num_list.reverse()
print(num_list)

# 모두 지우기

# num_list.clear()
print(num_list)

# 다양한 자료형 함께 사용

mix_list = ["안유진", 20, True]
print(mix_list)

# 리스트 확장

num_list.extend(mix_list)
print(num_list)