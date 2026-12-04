import pytest as py 

class Test_faild:
    @py.mark.order(2)
    def test_first(self):
        print("test case 1")
        


    @py.mark.order(1)
    def test_second(self):
            print("test case 2")
            

    @py.mark.order(3)
    def test_third(self):
                print("test case 3 ")
                
