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

### Задание 2.

```cpp
#include "box.h"
#include <algorithm>
#include <iostream>

class extbox : public box {
protected:
    double thickness;

public:
    extbox(double l, double w, double h, double t)
        : box(l, w, h), thickness(t) {}

    double volume() const {
        const double innerLength = std::max(0.0, length - 2 * thickness);
        const double innerWidth  = std::max(0.0, width  - 2 * thickness);
        const double innerHeight = std::max(0.0, height - 2 * thickness);

        return innerLength * innerWidth * innerHeight;
    }

    void addr() const {
        box::addr();
        std::cout << "thickness: " << &thickness << '\n';
    }

    void print() const {
        box::print();
        std::cout << "thickness: " << thickness << '\n';
    }
};

int main() {
    extbox b(10, 6, 3, 1);

    b.print();
    b.addr();
    std::cout << "Inner volume: " << b.volume() << '\n';

    return 0;
}
```
