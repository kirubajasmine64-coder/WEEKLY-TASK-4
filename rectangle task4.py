
class Rectangle:

    def __init__(self, length, breadth):
        self.length = length
        self.breadth = breadth
    
    
    def calculate_area(self):
        return self.length * self.breadth
    
    
    def update_dimensions(self, new_length, new_breadth):
        self.length = new_length
        self.breadth = new_breadth
        print("Dimensions updated successfully!")

rect1 = Rectangle(10, 5)

print("Initial Area:", rect1.calculate_area())

rect1.update_dimensions(20, 8)

print("Updated Area:", rect1.calculate_area())

