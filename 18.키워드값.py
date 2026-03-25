import sys
sys.stdout.reconfigure(encoding="utf-8")

def profile(name, age, main_lang):
    print(name, age, main_lang)

profile(name="한효주", main_lang="파이썬", age=20)
profile(main_lang="자바", age=25, name="한고은")