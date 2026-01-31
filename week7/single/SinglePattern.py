import threading


class SinglePattern:
    _instance=None
    _lock=threading.Lock()

    def __new__(cls):
        # Double Checking Lock( DCL ensures only instance)
        if cls._instance is None:
           with cls._lock:
               if cls._instance is None:
                   cls._instance=super().__new__(cls)
        return cls._instance
    
        # None Single patterm
        # cls._instance=super().__new__(cls)
        # return cls._instance
    
if __name__=="__main__":
    a=SinglePattern()
    b=SinglePattern()
    print(a==b)
           