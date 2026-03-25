import sys
sys.stdout.reconfigure(encoding="utf-8")

def open_account():
    print("새로운 계좌가 생성되었습니다.")

def deposit(balance, money):
    print("입금이 완료되었습니다. 잔액은 {0}원 입니다.".format(balance + money))
    return balance + money

def withdraw(balance, money):
    if balance >= money: #잔액이 출금액보다 많으면
        print("출금이 완료되었습니다. 잔액은 {0}원 입니다.".format(balance - money))
        return balance - money
    else:
        print("잔액이 부족합니다. 잔액은 {0}원 입니다.".format(balance))
        return balance

def withdraw_nigth(balance, money): #밤에 출금
    commission = 100 #수수료
    if balance >= money+commission:
        print("출금이 완료되었습니다. 잔액은 {0}원 입니다.".format(balance -money - commission))
        return commission, balance - money - commission
    else:
        print("잔액이 부족합니다. 잔액은 {0}원 입니다.".format(balance))
        return balance

balance = 0  # 잔액
balance = deposit(balance, 1000)
balance = withdraw(balance, 500)
balance = withdraw_nigth(balance, 400)
print(balance)
