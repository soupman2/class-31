from abc import ABC, abstractmethod

class absclass(ABC):
    def print(self,x):
        print("passed value:", x)

    @abstractmethod
    def task(self):
        print("secretise")


class accessible(absclass):
    def task(self):
        print("you're in(it said secretise)")

obj=accessible()
obj.task()
obj.print(4)