import sys
sys.stdout.reconfigure(encoding="utf-8")

import pickle

# profile_file = open("profile.pickle", "wb")
# profile = {"이름" : "아이린", "나이" : 30, "취미" : ["골프","수영","독서"]}
# print(profile)
# pickle.dump(profile, profile_file)
# profile_file.close()

profile_file = open("profile.pickle", "rb")
profile = pickle.load(profile_file)
print(profile)
profile_file.close