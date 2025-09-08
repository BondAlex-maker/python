class Rectangle:
    def __init__(self, width, height):
        self.width = width
        self.height = height

    def __str__(self):
        return f"Rectangle(width={self.width}, height={self.height})"

    def set_width(self, width):
        self.width = width

    def set_height(self, height):
        self.height = height

    def get_area(self):
        return self.width * self.height

    def get_perimeter(self):
        return 2 * self.width + 2 * self.height

    def get_diagonal(self):
        return (self.width ** 2 + self.height ** 2) ** .5

    def get_picture(self):
        if self.width > 50 or self.height > 50:
            return 'Too big for picture.'
        picture = ''
        for h in range(self.height):
            picture += self.width * '*' + '\n'
        return picture

    def get_amount_inside(self, cls):
        return self.width // cls.width * self.height // cls.height


class Square(Rectangle):
    def __init__(self, side):
        super().__init__(side, side)  # call Rectangle's __init__ with width = height = side

    def __str__(self):
        return f"Square(side={self.width})"

    def set_side(self, side):
        super().__init__(side, side)

    def set_width(self, width):
        super().__init__(width, width)

    def set_height(self, height):
        super().__init__(height, height)


print(Rectangle(4,8).get_amount_inside(Rectangle(3, 6)))
