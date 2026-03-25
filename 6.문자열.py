import sys
sys.stdout.reconfigure(encoding="utf-8")

sentence = '나는 소년입니다.'
print(sentence)
sentence = "파이썬은 쉽습니다."
print(sentence)

sentence = """
나는 소년입니다.
파이썬은 쉽습니다.
"""
print(sentence)

jumin = "890110-1234567"

print("성별: " + jumin[7])
print("연: " + jumin[0:2]) # 0 부터 2 직전까지 (0,1)
print("월: " + jumin[2:4])
print("일: " + jumin[4:6])

print("생년월일: " + jumin[:6]) # 처음부터 6직전까지
print("뒷자리: " + jumin[7:]) # 7부터 끝까지
print("뒷자리(뒤에서 부터): " + jumin[-7:]) # 뒤에서 7번째 부터 끝까지


python = "Python is Amazing"
print(python.lower())
print(python.upper())
print(python[0].isupper())
print(python[0].islower())
print(len(python))
print(python.replace("Python", "Java"))

index = python.index("n")
print(index)
index = python.index("n", index + 1)
print(index)

print(python)
print(python.find("Java"))

print("a" + "b")
print("a" , "b")

print("나는 %d살입니다" % 20)
print("나는 %s을(를) 좋아해요" % "파이썬")
print("Apple은 %c로 시작해요" % 'A')

print("나는 %s살 입니다" % 20)
print("나는 %s색과 %s색을 좋아해요" %("파랑", "노랑"))

print("나는 {}살 입니다.".format(50))
print("나는 {}색과 {}색을 좋아합니다".format("빨간", "파랑"))
print("나는 {0}색과 {1}색을 좋아합니다".format("빨간", "파랑"))
print("나는 {1}색과 {0}색을 좋아합니다".format("빨간", "파랑"))

print("나는 {age}살이며, {color}색을 좋아해요".format(age = 20, color = "파랑"))

age = 20
color = "빨간"

print(f"나는 {age}살이며, {color}색을 좋아해요.")


# \n : 줄바꿈
print("백문이 불여일견\n백견이 불여일타")

# \" \' : 문장 내에서 따옴표

print("저는 '천재' 입니다.")
print('저는 "천재" 입니다.')
print("저는 \"천재\" 입니다.")
print('저는 \'천재\' 입니다.')

# \r : 커서를 맨 앞으로 이동

print("Red Apple\rPine")

# \b : 백스페이스 (한 글자 삭제)

print("Redd\bApple")

# \t : 탭

print("Red\tApple")

site = "http://naver.com"
rule1 = site[7:site.index(".")]
rule2 = len(rule1)
rule3 = rule1.count("e")
password = rule1[:3] + str(rule2) + str(rule3) + "!"
print(site + "의 비밀번호는", password, "입니다.")