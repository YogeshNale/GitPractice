class parent:

        def __init__(self,name,surname):
                self.name=name
                self.surname=surname

        

        def class1Function(self):
            print(self.name,self.surname)


        def classFunction2(self,name):
                print(self.name)

    


class child(parent):

    def __init__(self,name,surname):
         super().__init__(name,surname)
         print("its child class constructor")

 

    def childClass(self):
        print("child CLass Method")



class grandchildclass(child):

      def __init__(self,name,surname,belong):
            super().__init__(name,surname)
            self.belong=belong

      def grandchildfunction(self):
            print(f"method from {self.belong}")
                       

      

      


a=grandchildclass("Yogesh","NALE","Grand child")
a.classFunction2("JJ")
a.class1Function()
a.childClass()
a.grandchildfunction()
