class Rectangle:
    def __init__(self, width, height):
        self.width = width
        self.height = height
        pass

    def area(self):
        return self.height * self.width
    
r1 = Rectangle(5, 3)
print(r1.area())