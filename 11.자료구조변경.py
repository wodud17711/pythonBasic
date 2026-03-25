import sys
sys.stdout.reconfigure(encoding="utf-8")

# 자료구조 변경

menu = {"커피", "우유", "주스"}
print(menu, type(menu))

menu = list(menu)
print(menu, type)

menu = tuple(menu)
print(menu, type(menu))

menu = set(menu)
print(menu, type(menu))


##################################################

from random import *

number = range(1,21)
number = list(number)
shuffle(number)
first = sample(number, 1)
number.pop(number.index(first[0]))
second = sample(number, 3)

print("-- 당첨자 발표 --")
print("치킨 당첨자 :",first[0])
print("커피 당첨자 :",second)