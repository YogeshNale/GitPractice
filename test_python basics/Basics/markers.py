
import pytest as py
import pytest_check as check

class TestMarker:

    @py.mark.skip()
    def test_skipTest(self):
        print("This test is skipped")

    @py.mark.xfail(reason="issue not solved")
    @py.mark.reg
    def test_failTest(self):
        print('This tets is failded')
        assert 2 ==2 ,"Failed"

  

    @py.mark.sanity
    def test_customMarker(self):
        print("custom Marker second ")

    @py.mark.reg
    def test_customMarker1(self):
        print("custom Marker first")
         
            
     