import random
# 271
class Account:
    account_count = 0 # 272 클래스 변수
    
    def __init__(self, name, balance):
        self.deposit_count = 0 # 277
        self.deposit_log = []
        self.withdraw_log = [] # 280
        
        self.name = name
        self.balance = balance
        self.bank = "SC은행"
        
        num1 = random.randint(0, 999)
        num2 = random.randint(0, 99)
        num3 = random.randint(0, 999999)
        
        num1 = str(num1).zfill(3)
        num2 = str(num2).zfill(2)
        num3 = str(num3).zfill(6)
        self.account_number = num1 + '-' + num2 + '-' + num3
        
        Account.account_count += 1
    
    def get_account_num(cls):
        print(cls.account_count) # 273 클래스 변수 출력
        
    def deposit(self, amount):
        if amount >= 1:
            self.deposit_log.append(amount) # 280
            self.balance += amount # 274
            
            self.deposit_count += 1
            if self.deposit_count % 5 == 0:
                self.balance = (self.balance * 1.01) # 277
        
    def withdraw(self, amount):
        if self.balance > amount:
            self.withdraw_log.append(amount) # 280
            self.balance -= amount # 275
            
    def display_info(self):
        print("은행이름: ", self.bank)
        print("예금주: ", self.name)
        print("계좌번호: ", self.account_number)
        print("잔고: ", f"{self.balance:,}") # 276
        
    # 280
    def withdraw_history(self):
        for amount in self.withdraw_log:
            print(amount)
    
    def deposit_history(self):
        for amount in self.deposit_log:
            print(amount)
    
data = []
k = Account("KIM", 1000000)
l = Account("LEE", 10000)
p = Account("PARK", 10000)

data.append(k)
data.append(l)
data.append(p)

print(data) # 278 

for c in data:
    if c.balance >= 1000000:
        c.display_info()
        