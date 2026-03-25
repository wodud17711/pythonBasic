import sys
sys.stdout.reconfigure(encoding="utf-8")

# 빈 자리는 빈공간으로 두고, 오른쪽 정렬을 하되, 총 10자리 공간을 확보.
print("{0: >10}".format(500))

# 양수일 때 +로 표시, 음수일 때 -로 표시
print("{0: >+10}".format(500))
print("{0: >+10}".format(-500))

# 왼쪽 정렬하고, 빈칸을 _로 채움
print("{0:_<10}".format(500))

# 3자리 마다 ',' 찍어 주기
print("{0:,}".format(1000000000))

# 3자리 마다 ',' 찍고, + - 부호 붙이기
print("{0:+,}".format(1000000000))
print("{0:+,}".format(-1000000000))

# 소수점 출력
print("{0:f}".format(5/3))