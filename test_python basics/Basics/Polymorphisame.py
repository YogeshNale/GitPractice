class overloading:

    def __init__(self,name):
         self.name=name
    
    def userdetail(self):
            print("This is user detail method")

    def userdetail(self,surname):
     print(f"this id user detail method 2 {self.name ,surname}")




class overriding(overloading):
     def __init__(self,name):
        super().__init__(name)
    
     def userdetail(self):
          print("detail method from child class")


obj=overriding("Yogesh")
obj.userdetail("ss")

    
      
     
    