import pytest as py 

@py.fixture(scope='module')
def test_fixture():
        print("fixture Start")
        
        yield
        print("fixture stop")
    


    



       