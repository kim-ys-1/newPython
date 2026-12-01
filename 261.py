# 261
class Stock:
    #pass
    # 262
    def __init__(self, name, code, per, pbr, dividend):
        self.name = name
        self.code = code
        self.per = per # 266
        self.pbr = pbr
        self.dividend = dividend
    
    # 263    
    def set_name(self, name):
        self.name = name
        
    # 264
    def set_code(self, code):
        self.code = code
        
    # 268
    def set_per(self, per):
        self.per = per
        
    def set_pbr(self, pbr):
        self.pbr = pbr
    
    def set_dividend(self, dividend):
        self.dividend = dividend
        
    # 265    
    def get_name(self):
        return self.name
    
    def get_code(self):
        return self.code
    
        
삼성 = Stock("삼성전자", "005930") # 262

print(삼성.get_name())
print(삼성.get_code()) # 265


a = Stock(None, None)
a.set_name("삼성전자") # 263
a.set_code("005930") # 264

a = Stock("삼성전자", "005930", 15.79, 1.33, 2.83) # 267

# 269
삼성.set_per(12.75)

# 270
datas = []
x = Stock("삼성전자", "005930", 15.79, 1.33, 2.83)
y = Stock("현대차", "005380", 8.70, 0.35, 4.27)
z = Stock("LG전자", "066570", 317.34, 0.69, 1.37)

datas.append(x)
datas.append(y)
datas.append(z)

for data in datas:
    print(data.code, data.per)