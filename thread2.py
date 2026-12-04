from threading import Thread 
import time
def t2():
    for i in range(0,5):
        if(i%2==0):
            print("Even numbers:  ",i)
            time.sleep(2)
        else:
            print("Odd numbers:   ",i) 
            time.sleep(3)
    

t12=Thread(target=t2)
t12.start()
t12.join()
print("program")