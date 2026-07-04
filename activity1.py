from abc import ABC, abstractmethod

class las(ABC):

    def print(self, x):
        print("passed value: ",x)

    @abstractmethod
    def task(self):
        print("we are insdie las task")

class test_class(las):
    def task(self):
        print("we are inside test class task")

test_obj = test_class()
test_obj.task()
test_obj.print(100)                    