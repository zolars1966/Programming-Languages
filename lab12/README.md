# Языки программирования
## Лабораторная работа 12

### Задание 1.

```cpp
#include <iostream>

class box {
private:
    double length;
    double widht;
    double height;

public:
    box(double l, double w, double h):
        length(l), widht(w), height(h) {}
};

int main() {
    box b(2.0, 3.0, 4.0);

    std::cout << "Размер объекта box: " << sizeof(b) << " байт\n";
    return 0;
}
```

Размер объекта будет 24 байта. Точное значение зависит от реализации и выравнивания данных на платформе. Поля закрытые (`private`), поэтому обратиться к ним напрямую из `main` нельзя — это и есть один из способов инкапсуляции.

---

### Задание 2.

```cpp
#include <iostream>

class box {
private:
    double length;
    double widht;
    double height;

public:
    box(double l, double w, double h):
        length(l), widht(w), height(h) {}

    double volume() const {
        return length * widht * height;
    }

    double surface_area() const {
        return 2 * (length * widht + length * height + widht * height);
    }
};

int main() {
    box b(2.0, 3.0, 4.0);

    std::cout << "Объём: " << b.volume() << '\n';
    std::cout << "Площадь поверхности: " << b.surface_area() << '\n';
    std::cout << "Размер объекта: " << sizeof(b) << " байт\n";

    return 0;
}
```

**Изменился ли размер объекта?** Нет. Методы класса не хранятся внутри каждого объекта: при вызове метод получает указатель `this` на конкретный объект. Поэтому добавление методов не увеличивает объём памяти, занимаемый его полями. Размер по-прежнему определяется данными объекта и возможным выравниванием.

---

### Задание 3.

```cpp
#include <iostream>

class box {
private:
    double length;
    double widht;
    double height;

public:
    box(double l, double w, double h)
        : length(l), widht(w), height(h) {}

    double volume() const {
        return length * widht * height;
    }

    double surface_area() const {
        return 2 * (length * widht + length * height + widht * height);
    }
};

int main() {
    box *x = new box(2.0, 3.0, 4.0);
    box *y = new box(1.0, 5.0, 2.0);

    std::cout << "Коробка x:\n";
    std::cout << "Объём: " << x->volume() << '\n';
    std::cout << "Площадь поверхности: " << x->surface_area() << "\n\n";

    std::cout << "Коробка y:\n";
    std::cout << "Объём: " << y->volume() << '\n';
    std::cout << "Площадь поверхности: " << y->surface_area() << '\n';

    delete x;
    delete y;

    return 0;
}
```

---

### Задание 4.

```cpp
#include <iostream>

class box {
private:
    double length;
    double widht;
    double height;
    static int object_count;

public:
    box(double l, double w, double h)
        : length(l), widht(w), height(h) {
        ++object_count;
    }

    void print_addresses() const {
        std::cout << "length: " << static_cast<const void*>(&length) << '\n';
        std::cout << "widht:  " << static_cast<const void*>(&widht) << '\n';
        std::cout << "height: " << static_cast<const void*>(&height) << '\n';
        std::cout << "object_count: "
                  << static_cast<const void*>(&object_count) << "\n\n";
    }

    static int get_object_count() {
        return object_count;
    }
};

int box::object_count = 0;

// Глобальный объект: статическая память.
box global_box(1.0, 2.0, 3.0);

int main() {
    // Динамическая память.
    box* heap_box = new box(2.0, 3.0, 4.0);

    // Локальный объект (стек).
    box stack_box(3.0, 4.0, 5.0);

    std::cout << "Глобальный объект:\n";
    global_box.print_addresses();

    std::cout << "Объект в куче:\n";
    heap_box->print_addresses();

    std::cout << "Локальный объект:\n";
    stack_box.print_addresses();

    std::cout << "Всего создано объектов: "
              << box::get_object_count() << '\n';

    delete heap_box;
    return 0;
}
```

- У каждого объекта свои поля `length`, `widht` и `height`, поэтому их адреса различаются.
- Статическое поле `object_count` существует в одном экземпляре на весь класс. Поэтому его адрес во всех трёх вызовах будет одинаковым.
- Глобальный объект создаётся в статической памяти до начала `main`, локальный — при выполнении объявления внутри `main`, динамический — при вызове `new`.
- Вызов `delete` освобождает динамический объект. Глобальный и локальный объекты уничтожаются автоматически в соответствии со временем жизни.

Счётчик показывает количество созданных объектов, а не количество объектов, которые существуют в данный момент: деструктор для уменьшения счётчика не добавлялся.

---

### Задание 5.

```cpp
#include <iostream>

class box {
private:
    double length;
    double widht;
    double height;

public:
    box(double l, double w, double h)
        : length(l), widht(w), height(h) {}

    double volume() const {
        return length * widht * height;
    }

    void print() const {
        std::cout << "Объём: " << volume() << '\n';
    }
};

int main() {
    box* x = new box(2.0, 3.0, 4.0);
    box* y = new box(1.0, 2.0, 3.0);

    std::cout << "До присваивания:\n";
    std::cout << "x: ";
    x->print();
    std::cout << "y: ";
    y->print();

    // Копируем объект y в объект x.
    *x = *y;

    std::cout << "\nПосле *x = *y:\n";
    std::cout << "x: ";
    x->print();
    std::cout << "y: ";
    y->print();

    // Теперь оба указателя указывают на один объект.
    delete x;
    x = y;

    std::cout << "\nПосле x = y:\n";
    std::cout << "Адрес x: " << x << '\n';
    std::cout << "Адрес y: " << y << '\n';

    delete x;

    return 0;
}
```

---

### Задание 6.

```cpp
#include <iostream>
#include <stdexcept>

class rational {
private:
    long long nom;
    unsigned long long denom;

public:
    // По умолчанию получаем 0/1.
    rational() : nom(0), denom(1) {}

    // Позволяет написать rational r = 3;
    rational(long long n) : nom(n), denom(1) {}

    // Позволяет написать rational r(-2, 3);
    rational(long long n, unsigned long long d)
        : nom(n), denom(d) {
        if (d == 0)
            throw std::invalid_argument("Знаменатель не может быть равен нулю");
    }

    // Конструктор копирования.
    rational(const rational &other)
        : nom(other.nom), denom(other.denom) {}

    void print() const {
        std::cout << nom << '/' << denom << '\n';
    }
};

int main() {
    rational a;
    rational r = 3;
    rational b(-2, 3);
    rational t = b;

    std::cout << "По умолчанию: ";
    a.print();

    std::cout << "Из целого числа: ";
    r.print();

    std::cout << "Из двух аргументов: ";
    b.print();

    std::cout << "Копия дроби: ";
    t.print();

    return 0;
}
```

---

### Задание 7.

```python
class Point:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def __str__(self):
        return f"Point({self.x}, {self.y})"


# Проверка работы класса.
p1 = Point(2, 5)
p2 = Point(-1, 3)

print(p1)
print(p2)
print("Координата x первой точки:", p1.x)
print("Координата y первой точки:", p1.y)
```

---

### Задание 8.

```python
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


# Проверка работы классов.
p1 = Point(1, 8)
p2 = Point(6, 3)
rectangle = Rectangle(p1, p2)

print(rectangle)
```

---

### Задание 9.

```python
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


# Функция объявлена отдельно от класса.
def rectangle_area(self):
    width = abs(self.bottom_right.x - self.top_left.x)
    height = abs(self.top_left.y - self.bottom_right.y)
    return width * height


# Добавляем метод классу во время работы программы.
Rectangle.area = rectangle_area

rectangle = Rectangle(Point(1, 8), Point(6, 3))

print(rectangle)
print("Площадь прямоугольника:", rectangle.area())
```

---

### Задание 10.

Создадим класс `Segment` с двумя точками и методом `length()`. Затем создадим объект `Rectangle` и изменим его класс на `Segment` через атрибут `__class__`.

У обоих классов обычные экземпляры с совместимой структурой: они хранят точки в полях `top_left` и `bottom_right`. Поэтому в данном примере смена класса допустима.

```python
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
segment = Segment(Point(0, 0), Point(3, 4))
print("\nОтдельный отрезок:")
print(segment)
print("Длина:", segment.length())
```

---

## Дополнительные задания.

### Задание 1.

```cpp
#include <cmath>
#include <iomanip>
#include <iostream>
#include <stdexcept>
#include <vector>

class matrix {
private:
    std::size_t n;
    std::vector<std::vector<double>> data;

public:
    matrix(std::size_t size)
        : n(size), data(size, std::vector<double>(size, 0.0)) {
        if (size <= 0)
            throw std::invalid_argument("Размер матрицы должен быть положительным");
    }

    matrix(std::vector<std::vector<double>> val)
        : n(val.size()), data(val) {}

    std::size_t size() const {
        return n;
    }

    double& at(std::size_t row, std::size_t col) {
        return data.at(row).at(col);
    }

    double at(std::size_t row, std::size_t col) const {
        return data.at(row).at(col);
    }

    void print() const {
        for (const auto& row : data) {
            for (double value : row)
                std::cout << std::setw(10) << value;
            std::cout << '\n';
        }
    }

    double determinant() const {
        std::vector<std::vector<double>> a = data;
        double result = 1.0;
        int sign = 1;

        for (std::size_t col = 0; col < n; ++col) {
            // Ищем строку с максимальным по модулю элементом
            // в текущем столбце.
            std::size_t pivot = col;
            for (std::size_t row = col + 1; row < n; ++row)
                if (std::abs(a[row][col]) > std::abs(a[pivot][col]))
                    pivot = row;

            // Нулевой ведущий элемент означает нулевой определитель.
            if (std::abs(a[pivot][col]) < 1e-12)
                return 0.0;

            if (pivot != col) {
                std::swap(a[pivot], a[col]);
                sign = -sign;
            }

            const double diagonal = a[col][col];
            result *= diagonal;

            // Обнуляем элементы ниже ведущего.
            for (std::size_t row = col + 1; row < n; ++row) {
                const double factor = a[row][col] / diagonal;

                for (std::size_t j = col + 1; j < n; ++j)
                    a[row][j] -= factor * a[col][j];

                a[row][col] = 0.0;
            }
        }

        return sign * result;
    }

    matrix operator+(const matrix &other) const {
        if (n != other.n)
            throw std::invalid_argument("Для сложения размеры матриц должны совпадать");

        matrix result(n);
        for (std::size_t i = 0; i < n; ++i)
            for (std::size_t j = 0; j < n; ++j)
                result.data[i][j] = data[i][j] + other.data[i][j];

        return result;
    }

    matrix operator*(const matrix &other) const {
        if (n != other.n)
            throw std::invalid_argument("Для умножения размеры матриц должны совпадать");

        matrix result(n);

        for (std::size_t i = 0; i < n; ++i)
            for (std::size_t j = 0; j < n; ++j)
                for (std::size_t k = 0; k < n; ++k)
                    result.data[i][j] += data[i][k] * other.data[k][j];

        return result;
    }

    matrix operator*(double number) const {
        matrix result(n);

        for (std::size_t i = 0; i < n; ++i)
            for (std::size_t j = 0; j < n; ++j)
                result.data[i][j] = data[i][j] * number;

        return result;
    }
};

int main() {
    matrix a(2);
    matrix b(2);

    a = matrix({
        {1, 2},
        {3, 4}
    });

    b.at(0, 0) = 5;
    b.at(0, 1) = 6;
    b.at(1, 0) = 7;
    b.at(1, 1) = 8;

    std::cout << "Матрица A:\n";
    a.print();

    std::cout << "\nМатрица B:\n";
    b.print();

    std::cout << "\nA + B:\n";
    matrix sum = a + b;
    sum.print();

    std::cout << "\nA * B:\n";
    matrix product = a * b;
    product.print();

    std::cout << "\nA * 2:\n";
    matrix scaled = a * 2.0;
    scaled.print();

    std::cout << "\nОпределитель A: "
              << a.determinant() << '\n';

    return 0;
}

// Дополнительный оператор для умножения числа слева: 2 * A.
matrix operator*(double number, const matrix &value) {
    return value * number;
}
```
