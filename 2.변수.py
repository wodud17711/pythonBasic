import sys
sys.stdout.reconfigure(encoding="utf-8")

animal = "개"
name = "누렁이"
age = 5
hobby = "산책"
is_adult = age >= 3

print("우리집 개의 이름은 누렁이입니다.")
print("누렁이는 5살이며, 산책을 좋아합니다.")
print("누렁이는 어른일까요? True")

print("우리집" + animal + "의 이름은 " + name + "입니다")
print(name,"는",age,"살이며,",hobby,"을 좋아합니다.")
print(name + "는 어른일까요? " + str(is_adult))

# Quiz) 변수를 이용하여 다음 문장을 출력하세요.

# 변수명 : station

# 변수값 : "서면", "시청", "남포" 순서대로 입력

# 출력문장 : xx행 열차가 들어오고 있습니다.

station = "서면"

print(station + "행 열차가 들어오고 있습니다.")
