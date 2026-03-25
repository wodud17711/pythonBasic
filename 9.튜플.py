import sys
sys.stdout.reconfigure(encoding="utf-8")

menu = ("돈까스", "치즈돈까스")

print(menu[0])
print(menu[1])

# menu.add("생선까스")  튜플은 리스트처럼 변경불가 함으로 에러 발생

name = "김나비"
age = "20"
hobby = "코딩"

print(name, age, hobby)

(name, age, hobby) = ("박나비", 50, "낚시")
print(name, age, hobby)