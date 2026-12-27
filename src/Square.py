from src.Figure import Figure


class Square(Figure):
    def __init__(self, side):
        if side <= 0:
            raise ValueError("Сторона должна быть положительной")
        self.side = side

    def get_perimeter(self):
        return self.side * 4

    def get_area(self):
        return self.side ** 2

