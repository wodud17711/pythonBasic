import sys
sys.stdout.reconfigure(encoding="utf-8")

gun = 10

def checkpoint(soldiers): # 경계 근무
    global gun
    gun = gun - soldiers
    print("전체 총: {0}".format(gun))

def checkpoint_ret(gun, soldiers):
    gun = gun - soldiers
    print("전체 총: {0}".format(gun))
    return gun

print("전체 총: {0}".format(gun))
# checkpoint(2) # 2명 근무
gun = checkpoint_ret(gun, 2)
print("남은 총: {0}".format(gun))

#################################################



def std_weight(height, gender):
    if gender == "남자":
        standard = round(((height/100) * (height/100) * 22), 2)
        print("키 {0}cm {1}의 표준 체중은 {2}kg 입니다.".format(height, gender, standard))
        return standard
    else:
        standard = round(((height/100) * (height/100) * 21), 2)
        print("키 {0}cm {1}의 표준 체중은 {2}kg 입니다.".format(height, gender, standard))
        return standard
    
std_weight(175, "남자")