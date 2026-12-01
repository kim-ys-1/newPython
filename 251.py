# 251
# 클래스와 객체에 대해 설명:
# 클래스는 일종의 설계도로, 하나의 타입을 정의하는 방법입니다. 
# 클래스에는 관련있는 데이터와 함수를 한 데 모아 정의할 수 있습니다. 
# 클래스로 만들어진 결과물을 객체라고 합니다.

# 252
class Human:
    #pass
    # 254
    #def __init__(self):
    #    print("응애응애")
    # 255
    def __init__(self, name, age, gender):
        self.name = name
        self.age = age
        self.gender = gender
        
    def __del__(self): # 259
            print("나의 죽음을 알리지 말라")
        
    def who(self): # 257
        print("이름: {}, 나이: {}, 성별: {}".format(self.name, self.age, self.gender))
        
    def setInfo(self, name, age, gender): # 258
        self.name = name
        self.age = age
        self.gender = gender
        
    

areum = Human() # 253
# 255
areum = Human("아름", 25, "여자")
print(areum.name)
print(areum.age) # 256
print(areum.gender)
areum.who() # 257

areum = Human("모름", 0, "모름") # 258
areum.setInfo("아름", 25, "여자") # 258

# 260
"""
class OMG : 
    def print() :
        print("Oh my god")

>>> >>> myStock = OMG()
>>> myStock.print()
TypeError Traceback (most recent call last)
<ipython-input-233-c85c04535b22> in <module>()
----> myStock.print()

TypeError: print() takes 0 positional arguments but 1 was given

>>> 자기 자신이 들어가야 할 매개변수 self가 존재하지 않아서.
인스턴스 메서드를 호출할 때 
파이썬이 myStock 객체 자신을 첫 번째 인자로 자동 전달하지만, 
def print():에 이를 받을 self 매개변수가 정의되어 있지 않아서 발생합니다.
def print(self):로 self를 추가하거나, 
인스턴스 없이 클래스에서 바로 부르려면 
@staticmethod를 붙이면 됩니다.
"""

