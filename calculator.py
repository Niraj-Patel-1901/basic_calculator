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
m=Multiplication(2,3,4)
print(m.result())