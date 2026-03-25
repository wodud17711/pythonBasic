import sys
sys.stdout.reconfigure(encoding="utf-8")

absent = [2, 5]  # 결석
no_book = [7]

for student in range(1, 11):  # 1~10
    if student in absent:
        continue
    elif student in no_book:
        print("{0}은 다음부터 책을 가지고 오세요".format(student))
        break
    print("{0}, 책을 읽어봐".format(student))



#############################################################
from random import *

my_customer = 0

customer = []
for i in range(1,51):
    time = randrange(5, 51)
    if 5 <= time <= 15:
        print("[0]{0}번째 손님 (소요 시간 : {1}분)".format(i,time))
        my_customer += 1
    else:
        print("[]{0}번째 손님 (소요 시간 : {1}분)".format(i,time))

print("총 탑승 승객 :", my_customer, "분")