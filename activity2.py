from abc import ABC
class specimen(ABC):
    def move(self):
        pass
class creature1(specimen):
    def move(self):
        print("i can hunt")
class creature2(specimen):
    def move(self):
        print("i can sip")
class creature3(specimen):
    def move(self):
        print("i can zip")
class creature4(specimen):
    def move(self):
        print("i can snarl")
class creature5(specimen):
    def move(self):
        print("i can roar")
    


a=creature1()
a.move()
b=creature2()
b.move()
c=creature3()
c.move()
d=creature4()
d.move()
e=creature5()
e.move()
        
        

