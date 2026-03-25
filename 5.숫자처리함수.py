print(abs(-5))
print(pow(4,2)) # 4^2 = 4*4 = 16
print(max(5,12))
print(min(5,12))
print(round(3.14))
print(round(4.99))

from math import *

print(floor(4.99)) # 내림
print(ceil(3.14)) # 올림
print(sqrt(16)) # 제곱근

from random import *

print(random()) # 0.0 ~ 1.0 미만의 임의 값 생성
print(random()*10) # 0.0 ~ 10.0 미만의 임의 값 생성
print(int(random()*10)) # 0 ~ 10 미만의 임의 값 생성
print(int(random()*10)+1) # 0 ~ 10 이하의 임의 값 생성

print(int(random()*45)+1)
print(int(random()*45)+1)
print(int(random()*45)+1)
print(int(random()*45)+1)
print(int(random()*45)+1)
print(int(random()*45)+1)

print(randrange(1,46)) # 1 ~ 46 미만의 임의 값 생성

import sys
sys.stdout.reconfigure(encoding="utf-8")

print("오프라인 스터디 모임 날짜는 매월",
      int(randrange(4,29)) ,"일로 선정되었습니다.")

date = int(randrange(4,29))
print("오프라인 스터디 모임 날짜는 매월 " + str(date) + " 일로 선정되었습니다.")