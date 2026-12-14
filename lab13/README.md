# Языки программирования
## Лабораторная работа 13.

### Задание 1.

Создадим класс коробки с тремя защищёнными полями. `protected` позволяет обращаться к ним из методов самого класса и его наследников, но не напрямую из обычного кода `main`.

В определении класса первой строкой после комментария-пролога стоит `#pragma once`. Эту директиву обычно помещают в заголовочный файл, например `box.h`.

**Файл `box.h`:**

```cpp
#pragma once

#include <iostream>

class box {
protected:
    double length;
    double width;
    double height;

public:
    box(double l, double w, double h)
        : length(l), width(w), height(h) {}

    double volume() const {
        return length * width * height;
    }

    void addr() const {
        std::cout << "box object: " << this << '\n';
        std::cout << "length: " << &length << '\n';
        std::cout << "width:  " << &width << '\n';
        std::cout << "height: " << &height << '\n';
    }

    void print() const {
        std::cout << "box: "
                  << length << " x " << width << " x " << height
                  << '\n';
    }
};
```

Проверка:

```cpp
int main() {
    box b(10, 6, 3);

    b.print();
    b.addr();
    std::cout << "Volume: " << b.volume() << '\n';

    return 0;
}
```

Объём равен 10 × 6 × 3 = 180.
