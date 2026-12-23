# Языки программирования
## Лабораторная работа 13.

### Задание 1.

Создадим класс коробки с тремя защищёнными полями. `protected` позволяет обращаться к ним из методов самого класса и его наследников, но не напрямую из обычного кода `main`.

В определении класса первой строкой после комментария-пролога стоит `#pragma once`. Эту директиву обычно помещают в заголовочный файл, например `box.h`.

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

### Задание 3.

```cpp
#include <iostream>

int main() {
    box stackBox1(10, 6, 3);
    box stackBox2(4, 3, 2);

    extbox stackExt1(10, 6, 3, 1);
    extbox stackExt2(8, 5, 4, 0.5);

    box* heapBox1 = new box(10, 6, 3);
    box* heapBox2 = new box(4, 3, 2);

    extbox* heapExt1 = new extbox(10, 6, 3, 1);
    extbox* heapExt2 = new extbox(8, 5, 4, 0.5);

    std::cout << "--- Stack objects ---\n";
    stackBox1.addr();
    stackBox2.addr();
    stackExt1.addr();
    stackExt2.addr();

    std::cout << "--- Heap objects ---\n";
    heapBox1->addr();
    heapBox2->addr();
    heapExt1->addr();
    heapExt2->addr();

    std::cout << "--- Sizes ---\n";
    std::cout << "sizeof(box) = " << sizeof(box) << '\n';
    std::cout << "sizeof(extbox) = " << sizeof(extbox) << '\n';

    std::cout << "--- Volumes ---\n";
    std::cout << stackBox1.volume() << '\n';
    std::cout << stackBox2.volume() << '\n';
    std::cout << stackExt1.volume() << '\n';
    std::cout << stackExt2.volume() << '\n';

    delete heapBox1;
    delete heapBox2;
    delete heapExt1;
    delete heapExt2;

    return 0;
}
```

**Схема расположения полей при обычном единичном наследовании:**

```text
Объект box (до добавления виртуальных функций)
+----------------------+
| length               |
+----------------------+
| width                |
+----------------------+
| height               |
+----------------------+

Объект extbox
+----------------------+
| базовая часть box    |
|  length              |
|  width               |
|  height              |
+----------------------+
| thickness            |
+----------------------+
```

Поля базового класса располагаются в составе объекта наследника перед добавленными полями наследника в типичной реализации C++. На этом этапе виртуальных функций ещё нет, поэтому служебный `vptr` не требуется. Компилятор может добавлять выравнивание и заполнители (padding), поэтому нельзя считать, что размер объекта всегда равен простой сумме размеров полей.

Стек и куча — разные области хранения, но способ размещения полей внутри объекта одного типа от этого не меняется. Адреса объектов и полей нужно получать непосредственно во время выполнения. `sizeof` показывает размер объекта, а не объём всей выделенной под него памяти вместе с накладными расходами менеджера кучи.

### Задание 4.

```cpp
int main() {
    box* y = new extbox(10, 6, 3, 1);

    std::cout << "Volume: " << y->volume() << '\n';
    y->print();
    y->addr();

    delete static_cast<extbox*>(y);
    return 0;
}
```

На этом этапе `volume()`, `print()` и `addr()` не виртуальны. Поэтому через `box*` будут вызваны реализации `box`, даже если фактический объект создан как `extbox`. Для `volume()` это даст 180 вместо 32. Методы `addr()` и `print()` в `extbox` скрывают одноимённые методы базового класса, но не обеспечивают динамический полиморфизм при вызове через `box*`.

Компилятор при раннем связывании определяет вызываемый метод на этапе компиляции по типу выражения (`box*`). Сам факт, что в памяти находится объект `extbox`, не меняет выбор невиртуального метода.

Чтобы не удалять производный объект через базовый указатель с невиртуальным деструктором, в этом коротком примере освобождаем память через указатель производного типа:

Преобразование указателя от наследника к предку допустимо неявно, но невиртуальный вызов выбирается по типу указателя. Для полиморфного поведения нужны виртуальные методы.

### Задание 5.

```cpp
virtual double volume() const {
    return length * width * height;
}

// Добавляем для последующего безопасного удаления через box*:
virtual ~box() = default;
```

В наследнике метод теперь действительно переопределяет виртуальную функцию. Можно добавить `override`, чтобы компилятор проверил корректность сигнатуры:

```cpp
double volume() const override {
    const double l = std::max(0.0, length - 2 * thickness);
    const double w = std::max(0.0, width - 2 * thickness);
    const double h = std::max(0.0, height - 2 * thickness);
    return l * w * h;
}
```

Проверка:

```cpp
int main() {
    box* ordinary = new box(10, 6, 3);
    box* extended = new extbox(10, 6, 3, 1);

    std::cout << ordinary->volume() << '\n';
    std::cout << extended->volume() << '\n';

    std::cout << "sizeof(box) = " << sizeof(box) << '\n';
    std::cout << "sizeof(extbox) = " << sizeof(extbox) << '\n';

    ordinary->addr();
    extended->addr();

    delete ordinary;
    delete extended;
    return 0;
}
```

Теперь вывод объёмов — 180 и 32. Вызов через базовый указатель выбирает реализацию по фактическому типу объекта во время выполнения. Это позднее связывание. Для следующих заданий, где объекты удаляются через `box*`, добавим в `box` виртуальный деструктор: `virtual ~box() = default;`. Он также делает класс полиморфным, что необходимо для `dynamic_cast` и `typeid`.

```text
=== Объекты на стеке ===

Обычная коробка:
box object: 0x16d34ad48
length:     0x16d34ad50
width:      0x16d34ad58
height:     0x16d34ad60
Размеры коробки: 10 x 6 x 3
Размер объекта: 32 байт
Объем: Вызван box::volume()
180

Расширенная коробка:
extbox object: 0x16d34ad20
box object: 0x16d34ad20
length:     0x16d34ad28
width:      0x16d34ad30
height:     0x16d34ad38
thickness:  0x16d34ad40
Размеры расширенной коробки: 10 x 6 x 3, толщина: 1
Размер объекта: 40 байт
Объем: Вызван extbox::volume()
480

=== Объекты в куче ===

Объект box через указатель box*:
box object: 0x1031cd230
length:     0x1031cd238
width:      0x1031cd240
height:     0x1031cd248
Размеры коробки: 10 x 6 x 3
Объем: Вызван box::volume()
180

Объект extbox через указатель box*:
extbox object: 0x1031cd270
box object: 0x1031cd270
length:     0x1031cd278
width:      0x1031cd280
height:     0x1031cd288
thickness:  0x1031cd290
Размеры расширенной коробки: 10 x 6 x 3, толщина: 1
Объем: Вызван extbox::volume()
480
```

Схема:

```text
box:
+----------------------+
| vptr                 |
+----------------------+
| length               |
| width                |
| height               |
+----------------------+

extbox:
+----------------------+
| базовая часть box    |
|  length              |
|  width               |
|  height              |
+----------------------+
| thickness            |
+----------------------+
```

Виртуальность меняет механизм вызова, но не меняет порядок пользовательских полей. Размер может увеличиться из-за служебного указателя и выравнивания. Через `box*` теперь вызывается `extbox::volume()`, если указатель указывает на объект `extbox`.

### Задание 6.

Вектор будет хранить указатели на базовый класс. Благодаря виртуальному `volume()` для каждого элемента вычисляется объём соответствующего фактического типа. Для безопасного удаления через `box*` у базового класса есть виртуальный деструктор.

```cpp
#include <algorithm>
#include <iostream>
#include <vector>

// Многа кода, зачим дублироват??

int main() {
    std::vector<box*> boxes = {
        new box(10, 6, 3),
        new extbox(10, 6, 3, 1),
        new box(4, 3, 2),
        new extbox(8, 5, 4, 0.5),
        new box(2, 2, 2),
        new extbox(6, 6, 6, 1),
        new box(7, 3, 2),
        new extbox(5, 4, 3, 0.5)
    };

    std::sort(boxes.begin(), boxes.end(),
        [](const box* a, const box* b) {
            return a->volume() < b->volume();
        });

    for (const box* item : boxes) {
        item->print();
        std::cout << "Volume: " << item->volume() << "\n\n";
    }

    for (box* item : boxes) {
        delete item;
    }

    return 0;
}
```

### Задание 7.

```cpp
#include <iostream>
#include <algorithm>

class contents {
protected:
    double price;
    double fragility;

public:
    contents(double p, double f) : price(p), fragility(f) {}
    virtual ~contents() = default;

    virtual double delivery_price() const {
        return 5.0 + price * 0.02 + fragility * 3.0;
    }

    virtual void addr() const {
        std::cout << "contents object: " << this << '\n';
        std::cout << "price: " << &price << '\n';
        std::cout << "fragility: " << &fragility << '\n';
    }
};

class package : public extbox, public contents {
public:
    package(double l, double w, double h, double t,
            double p, double f)
        : extbox(l, w, h, t), contents(p, f) {}

    double delivery_price() const override {
        const double sizeFactor = volume() * 0.01;
        return contents::delivery_price() + sizeFactor;
    }

    void addr() const {
        std::cout << "package object: " << this << '\n';
        extbox::addr();
        contents::addr();
    }
};

int main() {
    package stackPackage(10, 6, 3, 1, 1000, 2);
    package* heapPackage = new package(8, 5, 4, 0.5, 500, 1);

    std::cout << "--- Stack package ---\n";
    stackPackage.addr();
    std::cout << "Size: " << sizeof(stackPackage) << '\n';
    std::cout << "Delivery: " << stackPackage.delivery_price() << '\n';

    std::cout << "--- Heap package ---\n";
    heapPackage->addr();
    std::cout << "Size: " << sizeof(*heapPackage) << '\n';

    box* asBox = heapPackage;
    extbox* asExtbox = heapPackage;
    contents* asContents = heapPackage;

    std::cout << "--- Base pointers ---\n";
    std::cout << "box*: " << static_cast<void*>(asBox) << '\n';
    std::cout << "extbox*: " << static_cast<void*>(asExtbox) << '\n';
    std::cout << "contents*: " << static_cast<void*>(asContents) << '\n';

    std::cout << "Delivery through contents*: "
              << asContents->delivery_price() << '\n';

    delete heapPackage;
    return 0;
}
```

Схема:

```text
package
+----------------------------------+  адрес package
| базовая часть extbox             |  начинается здесь
|  базовая часть box               |
|   vptr                           |
|   length                         |
|   width                          |
|   height                         |
|  thickness                       |
+----------------------------------+
| базовая часть contents           |  может иметь другой адрес
|  vptr                            |
|  price                           |
|  fragility                       |
+----------------------------------+
```

```text
--- Stack package ---
package object: 0x16cef6d30
box object: 0x16cef6d48
length: 0x16cef6d48
width:  0x16cef6d50
height: 0x16cef6d58
thickness: 0x16cef6d60
contents object: 0x16cef6d30
price: 0x16cef6d38
fragility: 0x16cef6d40
Size: 56
Delivery: 31.32
--- Heap package ---
package object: 0x103609190 — адрес как у contents
box object: 0x1036091a8
length: 0x1036091a8
width:  0x1036091b0
height: 0x1036091b8
thickness: 0x1036091c0
contents object: 0x103609190
price: 0x103609198
fragility: 0x1036091a0
Size: 56
--- Base pointers ---
box*: 0x1036091a8
extbox*: 0x1036091a8 — Наследник box
contents*: 0x103609190 — Отдельный класс
Delivery through contents*: 18.84
```

Вызов `addr()` внутри `package` выводит адреса обеих базовых частей и их полей. Один объект при этом не превращается в несколько независимых объектов: это один объект, содержащий подобъекты базовых классов.

**Сложности множественного наследования в C++.**

- У базовых подобъектов могут быть разные адреса, поэтому преобразование указателей требует корректировки адреса.
- В разных базовых классах могут совпадать имена методов и полей; для выбора используется оператор `::`, например `contents::addr()`.
- При наследовании от общего предка по двум ветвям возникает проблема ромба: предок может оказаться в объекте дважды.
- Виртуальные функции и виртуальное наследование усложняют таблицы и механизм корректировки указателей.
- Множественное наследование увеличивает сложность компоновки объекта и иногда затрудняет сопровождение кода.

`package` объединяет функциональность коробки и содержимого. Указатели на разные базовые классы могут хранить разные адреса, поскольку указывают на соответствующие подобъекты. Множественное наследование удобно, когда класс действительно должен реализовать несколько независимых ролей, но требует аккуратной работы с именами и преобразованиями типов.

### Задание 8.

Вектор хранит указатели `box*`. Тип фактического объекта определим с помощью `dynamic_cast`. Для этого базовый класс должен быть полиморфным, то есть иметь хотя бы одну виртуальную функцию.

```cpp
#include <iostream>
#include <vector>

// Тута классы описаныЫыы

int main() {
    std::vector<box*> objects = {
        new box(2, 2, 2),
        new extbox(5, 4, 3, 0.5),
        new package(10, 6, 3, 1, 100, 2),
        new box(4, 3, 2),
        new extbox(8, 5, 4, 0.5),
        new package(7, 5, 3, 0.5, 200, 1)
    };

    int boxCount = 0;
    int extboxCount = 0;
    int packageCount = 0;

    for (box* object : objects) {
        // Проверяем от наиболее производного типа к базовому.
        if (dynamic_cast<package*>(object) != nullptr) {
            ++packageCount;
        } 
        else if (dynamic_cast<extbox*>(object) != nullptr) {
            ++extboxCount;
        } 
        else {
            ++boxCount;
        }
    }

    std::cout << "box: " << boxCount << '\n';
    std::cout << "extbox: " << extboxCount << '\n';
    std::cout << "package: " << packageCount << '\n';

    for (box* object : objects) {
        delete object;
    }

    return 0;
}
```

После двух проверок `dynamic_cast` оставшийся объект — обычный `box`, поскольку в векторе по условию находятся только три перечисленных типа.

Именно этот вариант предпочтителен, если в вектор гарантированно помещаются только три перечисленных типа. Проверки производятся в порядке `package`, `extbox`, `box`, потому что `package` также является `extbox` и `box`.

`dynamic_cast` проверяет фактический тип объекта во время выполнения. Если преобразование допустимо, возвращается ненулевой указатель, в противном случае — `nullptr`. Проверка производного класса должна идти раньше проверки его базового класса, иначе объект `package` будет посчитан как `extbox`.

Полиморфный базовый указатель позволяет хранить объекты разных классов в одном контейнере и определять их фактические типы во время выполнения.

---

## Дополнительные задания

### Дополнительное задание 1.

Адрес самого объекта строки и адрес её первого символа относятся к разным областям памяти. Объект `std::string` хранит служебные данные и управляет буфером символов. Символы могут находиться отдельно от объекта или внутри него — это зависит от реализации.

```cpp
#include <iostream>
#include <string>

int main() {
    std::string text = "Programming";

    std::cout << "Address of string object: "
              << static_cast<const void*>(&text) << '\n';

    std::cout << "Address of first character: "
              << static_cast<const void*>(text.data()) << '\n';

    std::cout << "First character: " << text[0] << '\n';

    return 0;
}
```

Адреса обычно различаются. `&text` — адрес объекта `std::string`, а `text.data()` — адрес первого символа символьного буфера.

Для коротких строк многие реализации используют оптимизацию SSO (small string optimization): символы хранятся прямо внутри памяти объекта `std::string`. Поэтому адрес первого символа может находиться внутри диапазона байтов самого объекта, но всё равно не обязан совпадать с адресом объекта. Для длинных строк буфер обычно размещается отдельно в динамической памяти.

`std::string` — не массив символов, а объект-обёртка, который управляет строковыми данными. Нельзя считать, что адрес объекта совпадает с адресом первого символа.

### Дополнительное задание 2.

```python
class Box:
    def __init__(self, length, width, height):
        self.length = length
        self.width = width
        self.height = height

    def volume(self):
        return self.length * self.width * self.height


class ExtBox(Box):
    def __init__(self, length, width, height, thickness):
        super().__init__(length, width, height)
        self.thickness = thickness

    def volume(self):
        inner_length = max(0, self.length - 2 * self.thickness)
        inner_width = max(0, self.width - 2 * self.thickness)
        inner_height = max(0, self.height - 2 * self.thickness)
        return inner_length * inner_width * inner_height


class Contents:
    def __init__(self, price, fragility):
        self.price = price
        self.fragility = fragility

    def delivery_price(self):
        return 5 + self.price * 0.02 + self.fragility * 3


class Package(ExtBox, Contents):
    def __init__(self, length, width, height, thickness, price, fragility):
        ExtBox.__init__(self, length, width, height, thickness)
        Contents.__init__(self, price, fragility)

    def delivery_price(self):
        return Contents.delivery_price(self) + self.volume() * 0.01


if __name__ == "__main__":
    parcel = Package(10, 6, 3, 1, 1000, 2)

    print("Volume:", parcel.volume())
    print("Delivery price:", parcel.delivery_price())
    print("MRO:", Package.mro())
    print("Object address:", hex(id(parcel)))
```

### Дополнительное задание 3.

```cpp
#include <iostream>

class Device {
public:
    virtual int start() {
        return 10;
    }

    virtual int process(int value) {
        return value + 5;
    }

    virtual int stop() {
        return 0;
    }
};

int main() {
    Device* device = new Device();

    std::cout << device->start() << '\n';
    std::cout << device->process(7) << '\n';
    std::cout << device->stop() << '\n';

    delete device;
    return 0;
}
```

#### 1. Создание объекта и установка `vptr`

В начале `_main` выделяется память:

```asm
mov x0, #8
bl  __Znwm
```

В `x0` передаётся размер выделяемой области — 8 байт. Затем вызывается `operator new(unsigned long)`, обозначенный как `__Znwm`. Возвращённый адрес объекта находится в `x0`.

Далее выполняются:

```asm
str xzr, [x0]
bl  __ZN6DeviceC1Ev
```

Перед вызовом конструктора память объекта обнуляется. Конструктор `Device` устанавливает указатель на таблицу виртуальных функций. Это видно в функции конструктора базовой части:

```asm
__ZN6DeviceC2Ev:
    ldr x0, [sp, #8]
    adrp x8, __ZTV6Device@GOTPAGE
    ldr x8, [x8, __ZTV6Device@GOTPAGEOFF]
    add x8, x8, #16
    str x8, [x0]
```

`x0` содержит адрес объекта. Символ `__ZTV6Device` обозначает таблицу виртуальных функций класса. После получения адреса таблицы к нему прибавляется 16 байт, а затем полученное значение записывается в начало объекта командой `str x8, [x0]`.

Таким образом, в данной реализации первые 8 байт объекта занимают скрытый указатель `vptr`. Это согласуется с тем, что `operator new` вызывается с аргументом `8`. Само устройство таблицы и её заголовка зависит от ABI; смещение `+16` здесь относится именно к используемой реализации.

#### 2. Вызов `start()`

Вызов первой виртуальной функции:

```asm
ldur x0, [x29, #-16]
ldr  x8, [x0]
ldr  x8, [x8]
blr  x8
```

Последовательность действий:

1. `ldur x0, [x29, #-16]` загружает адрес объекта `Device` в `x0`.
2. `ldr x8, [x0]` считывает из объекта `vptr`.
3. `ldr x8, [x8]` получает адрес первой записи виртуальной функции.
4. `blr x8` выполняет косвенный вызов по этому адресу.

Метод `start()` возвращает 10. На ARM64 целочисленный результат возвращается через `w0`.

#### 3. Вызов `process(7)`

Второй вызов представлен так:

```asm
ldur x0, [x29, #-16]
ldr  x8, [x0]
ldr  x8, [x8, #8]
mov  w1, #7
blr  x8
```

Сначала в `x0` загружается адрес объекта, затем из него считывается `vptr`. Инструкция `ldr x8, [x8, #8]` получает адрес второй записи таблицы. Смещение 8 байт соответствует размеру одного 64-битного указателя.

Команда `mov w1, #7` помещает аргумент `7` в регистр `w1`. По соглашению вызовов ARM64 скрытый указатель `this` передаётся в `x0`, а первый целочисленный аргумент метода — в `w1`. Затем `blr x8` вызывает функцию. Метод вычисляет `7 + 5` и возвращает 12.

#### 4. Вызов `stop()`

Третий вызов:

```asm
ldur x0, [x29, #-16]
ldr  x8, [x0]
ldr  x8, [x8, #16]
blr  x8
```

Здесь из таблицы выбирается третья запись — со смещением 16 байт. Дополнительные аргументы методу не нужны. `stop()` возвращает 0.

Следовательно, программа выводит:

```text
10
12
0
```

#### 5. Реализация виртуальных методов

В файле присутствуют отдельные реализации методов:

```asm
__ZN6Device5startEv:
    mov w0, #10
    ret
```

Это `Device::start()`: в регистр результата помещается 10, после чего выполняется возврат.

```asm
__ZN6Device7processEi:
    ldr w8, [sp, #4]
    add w0, w8, #5
    ret
```

Это `Device::process(int)`: значение аргумента загружается из стека, к нему прибавляется 5, результат записывается в `w0`.

```asm
__ZN6Device4stopEv:
    mov w0, #0
    ret
```

Это `Device::stop()`: метод возвращает ноль.

Имена функций записаны в декорированном (mangled) виде. Например, `__ZN6Device5startEv` соответствует методу `Device::start()`.

#### 6. Схема виртуального вызова

```text
Указатель Device*
      |
      v
+--------------------+
| объект Device      |
| vptr --------------+----+
+--------------------+    |
                          v
                 таблица виртуальных функций
                 +--------------------------+
                 | смещение 0: start()      |
                 +--------------------------+
                 | смещение 8: process()    |
                 +--------------------------+
                 | смещение 16: stop()      |
                 +--------------------------+
```

#### Вывод

В объекте хранится скрытый указатель `vptr`. При вызове виртуального метода программа считывает его, выбирает адрес нужной функции из таблицы и выполняет косвенный вызов инструкцией `blr`.

Записи трёх виртуальных функций находятся со смещениями 0, 8 и 16 байт. Это соответствует 64-битной ARM64-сборке с 8-байтовыми указателями. Пример демонстрирует, что адрес реализации виртуального метода выбирается через таблицу во время выполнения программы.

### Дополнительное задание 4.

**Файл `diamond.cpp`:**

```cpp
#include <iostream>

class A {
public:
    int a = 1;
};

class B : public A {
public:
    int b = 2;
};

class C : public A {
public:
    int c = 3;
};

class D : public B, public C {
public:
    int d = 4;
};

int main() {
    D object;

    A* aFromB = static_cast<B*>(&object);
    A* aFromC = static_cast<C*>(&object);

    std::cout << "D object: " << static_cast<void*>(&object) << '\n';
    std::cout << "A through B: " << static_cast<void*>(aFromB) << '\n';
    std::cout << "A through C: " << static_cast<void*>(aFromC) << '\n';

    std::cout << "&B::b: " << &object.b << '\n';
    std::cout << "&C::c: " << &object.c << '\n';
    std::cout << "&D::d: " << &object.d << '\n';
    std::cout << "A through B, field a: " << &aFromB->a << '\n';
    std::cout << "A through C, field a: " << &aFromC->a << '\n';

    std::cout << "sizeof(A): " << sizeof(A) << '\n';
    std::cout << "sizeof(B): " << sizeof(B) << '\n';
    std::cout << "sizeof(C): " << sizeof(C) << '\n';
    std::cout << "sizeof(D): " << sizeof(D) << '\n';

    aFromB->a = 10;
    aFromC->a = 20;

    std::cout << "A::a through B = " << aFromB->a << '\n';
    std::cout << "A::a through C = " << aFromC->a << '\n';

    return 0;
}
```

В `D` находятся две независимые подобласти `A`: одна внутри `B`, другая внутри `C`. Поэтому адреса `aFromB` и `aFromC` различаются, как и адреса соответствующих полей `a`. Обращение `object.a` было бы неоднозначным — компилятор не может самостоятельно выбрать одну из двух базовых подобластей.

Схема памяти:

```text
D
+---------------------------+
| B                         |
|  A                        |
|   a                       |
|  b                        |
+---------------------------+
| C                         |
|  A                        |
|   a                       |
|  c                        |
+---------------------------+
| d                         |
+---------------------------+
```

**Почему возникает проблема.** Общий предок `A` включён в конечный объект дважды. Это приводит к дублированию данных и неоднозначности преобразования `D*` в `A*`. Обращение к конкретной ветви можно явно записать как `object.B::a` или `object.C::a`.

**Вывод.** Обычное множественное наследование создаёт две копии общего предка. Если по смыслу модели `A` должен быть общим для обеих ветвей, такое дублирование нужно устранять виртуальным наследованием.

### Дополнительное задание 5.

```cpp
#include <iostream>

class A {
public:
    int a = 1;
};

class B : virtual public A {
public:
    int b = 2;
};

class C : virtual public A {
public:
    int c = 3;
};

class D : public B, public C {
public:
    int d = 4;
};

int main() {
    D object;

    A* fromB = static_cast<B*>(&object);
    A* fromC = static_cast<C*>(&object);
    A* direct = &object;

    std::cout << "D object: " << static_cast<void*>(&object) << '\n';
    std::cout << "A through B: " << static_cast<void*>(fromB) << '\n';
    std::cout << "A through C: " << static_cast<void*>(fromC) << '\n';
    std::cout << "A directly: " << static_cast<void*>(direct) << '\n';

    std::cout << "&A::a: " << &object.a << '\n';
    std::cout << "&B::b: " << &object.b << '\n';
    std::cout << "&C::c: " << &object.c << '\n';
    std::cout << "&D::d: " << &object.d << '\n';

    std::cout << "sizeof(A): " << sizeof(A) << '\n';
    std::cout << "sizeof(B): " << sizeof(B) << '\n';
    std::cout << "sizeof(C): " << sizeof(C) << '\n';
    std::cout << "sizeof(D): " << sizeof(D) << '\n';

    fromB->a = 42;
    std::cout << "A through C: " << fromC->a << '\n';

    return 0;
}
```

Теперь в конечном объекте `D` находится один общий подобъект `A`. Поэтому `fromB`, `fromC` и `direct` указывают на одну и ту же базовую подобласть, а изменение `a` через один путь видно через другой.

Схема:

```text
             +-----------+
             |     A     |
             |     a     |
             +-----------+
                ^     ^
               /       \
      +-----------+ +-----------+
      |     B     | |     C     |
      |     b     | |     c     |
      +-----------+ +-----------+
               \       /
                \     /
             +-----------+
             |     D     |
             |     d     |
             +-----------+
```

Для доступа к виртуальному базовому подобъекту компилятору может потребоваться дополнительная информация и корректировка адреса. Поэтому размеры `B`, `C` и `D` могут стать больше, чем в варианте без виртуального наследования.

**Вывод.** Виртуальное наследование гарантирует единственный общий подобъект `A` в наиболее производном объекте `D`. Это устраняет дублирование поля `a` и неоднозначность преобразования к `A*`, но делает компоновку и доступ к базовой части сложнее.

### Дополнительное задание 6.

#### Сравнение

| Особенность | C++ | Java |
|---|---|---|
| Множественное наследование классов | Поддерживается | Не поддерживается |
| Множественное наследование интерфейсов | Можно моделировать несколькими абстрактными базовыми классами | Поддерживается напрямую |
| Виртуальные методы | Нужно объявлять `virtual` | Обычные нестатические методы динамически диспетчеризуются |
| Абстрактный метод | Чисто виртуальная функция `= 0` | `abstract`-метод или метод интерфейса |
| Управление памятью | Вручную, RAII, умные указатели | Автоматическая сборка мусора |
| Объектная модель | Объекты могут храниться непосредственно, в том числе как подобъекты базовых классов | Переменные ссылочного типа содержат ссылки на объекты |

Интерфейс в Java задаёт набор операций, которые класс обязуется реализовать. Он позволяет одному классу реализовать несколько ролей без множественного наследования состояния нескольких классов. Интерфейс может содержать константы, абстрактные методы, а также `default`- и `static`-методы, но не является обычным классом с независимым набором полей экземпляра.

В C++ похожую конструкцию можно сделать с помощью абстрактных классов: объявить публичные чисто виртуальные функции и виртуальный деструктор. Класс, реализующий несколько интерфейсов, наследуется от нескольких таких абстрактных базовых классов.

#### Пример на Java

```java
interface Printable {
    void print();
}

interface Savable {
    void save();
}

class Report implements Printable, Savable {
    @Override
    public void print() {
        System.out.println("Report content");
    }

    @Override
    public void save() {
        System.out.println("Report saved");
    }
}

public class Main {
    public static void main(String[] args) {
        Report report = new Report();

        Printable printable = report;
        Savable savable = report;

        printable.print();
        savable.save();
    }
}
```

#### Пример на C++

```cpp
#include <iostream>

class Printable {
public:
    virtual void print() const = 0;
    virtual ~Printable() = default;
};

class Savable {
public:
    virtual void save() const = 0;
    virtual ~Savable() = default;
};

class Report : public Printable, public Savable {
public:
    void print() const override {
        std::cout << "Report content\n";
    }

    void save() const override {
        std::cout << "Report saved\n";
    }
};

int main() {
    Report report;

    const Printable* printable = &report;
    const Savable* savable = &report;

    printable->print();
    savable->save();

    return 0;
}
```

Оба варианта выводят:

```text
Report content
Report saved
```

В C++ указатели `Printable*` и `Savable*` могут иметь разные адреса, так как указывают на разные базовые подобъекты одного `Report`. Компилятор корректирует адрес при преобразовании. В Java ссылки обоих интерфейсных типов относятся к одному объекту, а детали их внутреннего представления скрыты от программиста.

**Вывод.** Интерфейсы Java позволяют задавать несколько сценариев поведения без множественного наследования классов. В C++ ту же идею реализуют абстрактные классы с чисто виртуальными методами. При этом C++ допускает множественное наследование состояния и требует учитывать расположение базовых подобъектов.

### Дополнительное задание 7.

```cpp
#include <iostream>

class progression {
public:
    virtual long long first() = 0;
    virtual long long next() = 0;
    virtual ~progression() = default;
};

class arithmetic_progression : public progression {
private:
    long long start;
    long long step;
    long long current;

public:
    arithmetic_progression(long long a, long long d)
        : start(a), step(d), current(a) {}

    long long first() override {
        current = start;
        return current;
    }

    long long next() override {
        current += step;
        return current;
    }
};

class geometric_progression : public progression {
private:
    long long start;
    long long factor;
    long long current;

public:
    geometric_progression(long long a, long long q)
        : start(a), factor(q), current(a) {}

    long long first() override {
        current = start;
        return current;
    }

    long long next() override {
        current *= factor;
        return current;
    }
};

class fibonacci_progression : public progression {
private:
    long long startA;
    long long startB;
    long long previous;
    long long current;

public:
    fibonacci_progression(long long a, long long b)
        : startA(a), startB(b), previous(a), current(b) {}

    long long first() override {
        previous = startA;
        current = startB;
        return previous;
    }

    long long next() override {
        const long long result = previous + current;
        previous = current;
        current = result;
        return result;
    }
};

int main() {
    progression *p[3];
    p[0] = new arithmetic_progression(1, 2);
    p[1] = new geometric_progression(1, 2);
    p[2] = new fibonacci_progression(1, 1);
    for (int i = 0; i < 3; i++) {
        for (auto x: p) {
            std::cout << x->first();
            for (int j = 0; j < 10; j++) {
                std::cout << ' ' << x->next();
            }
            std::cout << std::endl;
        }
    }
    for (int i = 0; i < 3; i++) {
        delete p[i];
    }
    return 0;
}
```

В каждом проходе будут выведены три строки:

```text
1 3 5 7 9 11 13 15 17 19 21
1 2 4 8 16 32 64 128 256 512 1024
1 1 2 3 5 8 13 21 34 55 89
```

Такой блок повторится три раза, поскольку именно это задаёт неизменяемая функция `main()` из условия.

**Вывод.** Общий абстрактный класс задаёт единый интерфейс, а дочерние классы реализуют разные алгоритмы получения следующего элемента. Вызовы через `progression*` используют позднее связывание. Виртуальный деструктор обеспечивает корректное удаление объектов наследников.

### Дополнительное задание 8.

```python
class Progression:
    def first(self):
        raise NotImplementedError

    def next(self):
        raise NotImplementedError


class ArithmeticProgression(Progression):
    def __init__(self, start, step):
        self.start = start
        self.step = step
        self.current = start

    def first(self):
        self.current = self.start
        return self.current

    def next(self):
        self.current += self.step
        return self.current


class GeometricProgression(Progression):
    def __init__(self, start, factor):
        self.start = start
        self.factor = factor
        self.current = start

    def first(self):
        self.current = self.start
        return self.current

    def next(self):
        self.current *= self.factor
        return self.current


class FibonacciProgression(Progression):
    def __init__(self, first_value, second_value):
        self.first_value = first_value
        self.second_value = second_value
        self.previous = first_value
        self.current = second_value

    def first(self):
        self.previous = self.first_value
        self.current = self.second_value
        return self.previous

    def next(self):
        result = self.previous + self.current
        self.previous = self.current
        self.current = result
        return result


def main():
    p = [
        ArithmeticProgression(1, 2),
        GeometricProgression(1, 2),
        FibonacciProgression(1, 1),
    ]

    for i in range(3):
        for x in p:
            print(x.first(), end="")
            for j in range(10):
                print(" " + str(x.next()), end="")
            print()


if __name__ == "__main__":
    main()
```
