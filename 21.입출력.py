import sys
sys.stdout.reconfigure(encoding="utf-8")

print("Python" , "Java")
print("Pyrhon" + "Java")
print("Python" , "Java" , sep=", ")
print("Python", "Java", "JavaScript", sep=" vs ")

print("Python", "Java", sep=", ", end="?")
print("무엇이 더 재미있을까요?")

scores = {"수학":0, "영어":50, "코딩":100}
for subject, score in scores.items():
    # print(subject, score)
    print(subject.ljust(8), str(score).rjust(4), sep=":")

for num in range(1, 21):
    print("대기번호: " + str(num).zfill(3))


# 표준 입출력

answer = input("아무 값이나 입력하세요: ")
print("입력하신 것은", answer, "입니다.")