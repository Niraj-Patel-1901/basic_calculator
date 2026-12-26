from abc import ABC,abstractmethod
class Calculator(ABC):
    @abstractmethod
    def result(self):
        pass
class Multiplication(Calculator):
    def __init__(self,*args):
        self.argument=args
    def result(self):
        result=1
        for items in self.argument:
            result*=items
        return result
class Addition(Calculator):
    def __init__(self,*args):
        self.argument=args
    def result(self):
        result=0
        for items in self.argument:
            result+=items
        return result
class Subtraction(Calculator):
    def __init__(self,*args):
        self.argument=args
    def result(self):
        result=0
        for items in self.argument:
            result-=items
        return result
class Division(Calculator):
    def __init__(self,dividend,divisor):
        self.dividend=dividend
        self.divisor=divisor
    def result(self):
        result=self.dividend/self.divisor
        return result
def calci():
    print('1.Multiplication')
    print('2.addition')
    print('3.subtraction')
    print('4.division')
    choice=input('Enter your choice')
    if choice=="1":
        k,y=[],1
        print("enter a number you want to mul and")
        while y!=0:
            k.append(int(input("enter a number: ")))
            print("enter 0 to stop ")
            print("enter 1 t continue adding ")
            y=int(input())

        m=Multiplication(*k)
        return m.result()
    elif choice =="2":
        
        k,y=[],1
        print("enter a number you want to add and")
        while y!=0:
            k.append(int(input("enter a number: ")))
            print("enter 0 to stop ")
            print("enter 1 t continue adding ")
            y=int(input())

        m=Addition(*k)
        return m.result()
    elif choice=="3":
        k,y=[],1
        print("enter a number you want to add and")
        while y!=0:
            k.append(int(input("enter a number: ")))
            print("enter 0 to stop ")
            print("enter 1 t continue adding ")
            y=int(input())

        m=Subtraction(*k)
        return m.result()
    elif choice=="4":
        a,b=map(int,input("Enter number for division").split(","))
        m=Division(a,b)
        return m.result()
# m=Multiplication(2,3,4)
# print(m.result())
print(calci())