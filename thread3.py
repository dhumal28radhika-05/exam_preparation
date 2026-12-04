from threading import Thread
import time
def square(num):
    #for i in range(1,10):
     print(f"{num*num} Squares")
     time.sleep(2)
def cube(num):
    #for i in range(1,10):
    print(f"{num*num*num} Cubes")
    time.sleep(3)
t1=Thread(target=square,args=(4,))#args gives tuples in return
t2=Thread(target=cube,args=(4,))
t1.start()
t1.join()
t2.start()
t2.join()

