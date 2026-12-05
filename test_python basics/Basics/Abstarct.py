from abc import ABC,abstractmethod

class abstractclass(ABC):
    
    @abstractmethod
    def abstractmethod(self):
        pass
    
    
    def unabstratmethod(self):
            print("unabstarct method")
    
    
class concreateClass(abstractclass):
    
    def concreateMethod(self):
        print("concreate")
    
    def abstractmethod(self):
        print("Implemented abstract method")


obj=concreateClass()
obj.concreateMethod()
obj.unabstratmethod()
obj.abstractmethod()