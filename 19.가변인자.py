import sys
sys.stdout.reconfigure(encoding="utf-8")

def profile(name, age, *language):
    print("이름: {0}\t나이: {1}\t".format(name, age), end = " ")
    for lang in language:
        print(lang, end= " ")
    print()

profile("안유진", 20, "Python", "Java", "C", "C++", "C#")
profile("장원영", 25, "Kotlin", "Swift")