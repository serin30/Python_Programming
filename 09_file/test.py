a = [1, 2]
b = a
c = a.copy()
b.append(3)
c.append(4)
print(a)  
print(b)  
print(c)  


class Animal:
    def eat(self):
        print("eat")


class Dog(Animal):
    def bark(self):
        print("woof")


d = Dog()
d.eat()
d.bark()
print(isinstance(d, Animal), isinstance(
    Animal(), Dog), issubclass(Dog, Animal))


class A:
    def __init__(self):
        print("A init")
        self.hello()

    def hello(self):
        print("A hello")


class B(A):
    def __init__(self):
        super().__init__()
        print("B init")

    def hello(self):
        print("B hello")


B()
