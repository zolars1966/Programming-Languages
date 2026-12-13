import math


class Point:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def __str__(self):
        return f"Point({self.x}, {self.y})"

    def __lt__(self, other):
        return self.x < other.x and self.y > other.y

    def __gt__(self, other):
        return self.x > other.x and self.y < other.y


class Rectangle:
    def __init__(self, top_left, bottom_right):
        if top_left < bottom_right:
            self.top_left = top_left
            self.bottom_right = bottom_right
        else:
            raise ValueError("Wrong Point ordEr!!!")

    def __str__(self):
        return (
            f"Rectangle(top_left={self.top_left}, "
            f"bottom_right={self.bottom_right})"
        )


class Segment:
    def __init__(self, start, end):
        self.top_left = start
        self.bottom_right = end

    def __str__(self):
        return (
            f"Segment(start={self.top_left}, "
            f"end={self.bottom_right})"
        )

    def length(self):
        dx = self.bottom_right.x - self.top_left.x
        dy = self.bottom_right.y - self.top_left.y
        return math.sqrt(dx ** 2 + dy ** 2)


# Сначала объект создаётся как Rectangle.
obj = Rectangle(Point(1, 8), Point(4, 4))

print("До изменения типа:")
print(obj)
print("Тип объекта:", type(obj).__name__)

# Меняем класс уже существующего объекта.
obj.__class__ = Segment

print("\nПосле изменения типа:")
print(obj)
print("Тип объекта:", type(obj).__name__)
print("Длина отрезка:", obj.length())

# Отдельная проверка обычного создания Segment.
segment = Segment(Point(3, 4), Point(0, 0))
print("\nОтдельный отрезок:")
print(segment)
print("Длина:", segment.length())