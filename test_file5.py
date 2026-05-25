class Person:
    def __init__(self, name: str, age: int) -> None:
        self.name = name
        self.age = age

    def basic_details(self) -> None:
        print(self.name + " " + str(self.age))

class Student(Person):
    def __init__(self, name: str, age: int, rank:int) -> None:
        super().__init__(name, age)
        self.rank = rank
    
    def show_rank(self) -> None:
        print(self.name + " " + str(self.age) + " " + str(self.rank))

obj_1 = Student("Mohan", 15, 33)

obj_1.basic_details()
obj_1.show_rank()