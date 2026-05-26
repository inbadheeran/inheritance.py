 # parent class
class parent:
       def __init__(self,eyes,agressive):
           self.eyes = eyes
           self.agressive = agressive
       def display(self):
            print("you have eyes", self.eyes)
            print("you are agressive", self.agressive)
# child class
class child(parent):
       def __init__(self,name, eyes, agressive, age):
           self.name = name
           self.age = age
           # invoking the __init__ of parent class
           # to access its attributes
           super().__init__(eyes, agressive)
# object creation
obj = child("inba",8,"black", True)
# calling method display
obj.display()
    