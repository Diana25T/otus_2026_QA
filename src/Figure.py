class Figure:

    def get_area(self):
        raise NotImplementedError

    def get_perimeter(self):
        raise NotImplementedError

    @property
    def area(self):
        return self.get_area()

    @property
    def perimeter(self):
        return self.get_perimeter()

    def add_area(self, figure):
        if not isinstance(figure, Figure):
            raise ValueError("Аргумент должен быть геометрической фигурой")
        return self.get_area() + figure.get_area()

