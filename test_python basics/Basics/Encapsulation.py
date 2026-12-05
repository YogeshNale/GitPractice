class encapsulation:

    def __init__(self,name,surname,age):
        self.name=name
        self._surname=surname
        self.__age=age


    def age(self):
        print(f" user {self.__age}")

obj=encapsulation("Yogesh","Nale",77)
a=obj.name="ssss"
b=obj._surname="sssssss"

print(a)
print(b)
obj.age()


    