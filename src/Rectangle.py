from src.Figure import Figure


class Rectangle(Figure):
    def __init__(self, width, height):
        if width <= 0 or height <=0:
            raise ValueError("Значения сторон должны быть положительными")

        self.width = width
        self.height = height

    def get_perimeter(self):
        return (self.width + self.height) * 2


    def get_area(self):
        return self.width * self.height




