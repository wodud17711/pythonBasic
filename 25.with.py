import sys
sys.stdout.reconfigure(encoding="utf-8")

import pickle

with open("profile.pickle", "rb") as profile_file:
    print(pickle.load(profile_file))



####################################################
# import os

# folder = r"C:\Users\ds\Desktop\python\reportFolder"
# os.makedirs(folder, exist_ok=True)

# for i in range(1, 51):
#     with open(folder + "/" + str(i) + "주차.txt", "w", encoding="utf-8") as report:
#         report.write("-"+ str(i) +" 주차 주간보고-")
#         report.write("부서 : ")
#         report.write("이름 : ")
#         report.write("업무 요약 : ")