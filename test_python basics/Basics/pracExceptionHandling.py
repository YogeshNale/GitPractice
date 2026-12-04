class exceptionHandaling:
    def handaleException():
            a=10
            div=0
    
            try:
                result=a/div
                print(result)
            except Exception as e:
                print(e)
            else :
                print("devision number is non zero")
            finally:
                print("Process Done")
    

    handaleException()