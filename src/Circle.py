import math
from src.Figure import Figure


class Circle(Figure):
    def __init__(self, radius):
        if radius <= 0:
            raise ValueError("Радиус должен быть положительным")
        self.radius = radius


    def get_perimeter(self):
        return 2 * math.pi * self.radius


    def get_area(self):
        return math.pi * self.radius ** 2


