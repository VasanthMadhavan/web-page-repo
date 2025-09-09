class Mammal:
    def walk(self):
        return "I am walking"


class Person(Mammal):
    def __init__(self, name):
        self.name = name

    def talk(self):
        return f"Hello, my name is {self.name}"


person1 = Person("Alice")
print(person1.talk())
print(person1.walk())
