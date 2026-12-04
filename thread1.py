from threading import Thread
import time
def t1():
    print("thread strated")
    time.sleep(2)
    print("thread ended")
t11=Thread(target=t1)
t11.start()
t11.join()
print("program started")