import sys
sys.stdout.reconfigure(encoding='utf-8')

customer = "토르"
# index = 5

# while index >= 1:
#     print("{0}님, 음료가 준비되었습니다. {1}번 남았습니다".format(customer, index))
#     index -= 1
#     if index == 0:
#         print("음료는 폐기처분 되었습니다.")

person = "Unknown"

while person != customer:
    print("{0}님, 음료가 준비되었습니다.".format(customer))
    person = input("이름이 어떻게 되세요?")