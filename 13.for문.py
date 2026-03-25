import sys
sys.stdout.reconfigure(encoding="utf-8")

# print("대기번호 :1")
# print("대기번호 :2")
# print("대기번호 :3")
# print("대기번호 :4")

for wating_no in range(1,6):
    print("대기번호 :{0}".format(wating_no))

starbucks = ["강동원", "차은우", "원빈"]

for customer in starbucks:
    print("{0}님, 음료가 준비되었습니다.".format(customer))