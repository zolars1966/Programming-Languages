# Языки программирования
## Лабораторная работа 14

### Задание 1 (2)

```cpp
#include <iostream>
#include <string>
#include <complex>

template <typename T>
T abs(T x) {
    return x < T{} ? -x : x;
}

template <typename T>
T min(T x, T y) {
    return x < y ? x : y;
}

template <typename T>
int sign(T x) {
    if (x > T{}) return 1;
    if (x < T{}) return -1;
    return 0;
}

int main() {
    std::cout << abs(-7) << ' ' << abs(-2.5) << '\n';
    std::cout << min(7, 3) << ' ' << min(2.5, -1.5) << '\n';
    std::cout << sign(-7) << ' ' << sign(0.0) << ' ' << sign(2.5) << '\n';

    std::string a = "apple", b = "pear";
    std::cout << min(a, b) << '\n'; // Для строк сравнение лексикографическое.
    std::cout << sign(a) << '\n';         // Формально работает, но это не знак числа.

    // Не компилируются:
    // abs(std::string("abc"));      // Нет унарного минуса и сравнения с нулём.
    // abs(std::complex<double>(3, 4)); // У complex нет оператора <.
    // min(std::complex<double>(1, 2), std::complex<double>(2, 1));
    // sign(std::complex<double>(1, 2));   // У complex нет операторов < и >.

    return 0;
}
```

1. **Сколько функций `abs` будет в исполняемом коде?** В приведённой программе реально вызываются две специализации: для `int` и `double`. Шаблон сам по себе машинной функцией не является: код создаётся при инстанцировании для используемых типов.
2. **Какие вызовы приводят к ошибкам?** Вызовы `abs` со `string` и `complex`, `min` с `complex` и `sign` с `complex`. Причина — необходимые операции не определены для этих типов. Вызов `min_value` со строками корректен, поскольку строки можно сравнивать.
3. **Требования к типам.** `abs`: сравнение с нулевым значением и унарный минус. `min`: оператор `<` и возможность вернуть выбранное значение типа `T`. `sign`: сравнения `<` и `>` с нулём.

---

### Задание 2 (2)

Предикат — любой вызываемый объект, который принимает элемент и возвращает значение, приводимое к `bool`. Функция создаёт новый вектор и не изменяет исходный.

```cpp
#include <iostream>
#include <vector>
#include <string>
#include <algorithm>

template <typename T, typename P>
std::vector<T> filter(const std::vector<T>& values, P pred) {
    std::vector<T> result;

    for (const T& value : values)
        if (pred(value))
            result.push_back(value);

    return result;
}

template <typename T>
void print(const std::vector<T>& values) {
    for (const auto& value : values)
        std::cout << value << ' ';

    std::cout << '\n';
}

int main() {
    std::vector<int> numbers{1, 2, 3, 4, 5, 6};
    print(filter(numbers, [](int x) { return x % 2 == 0; }));
    print(filter(numbers, [](int x) { return x > 3; }));

    std::vector<double> fractions{1.2, 2.5, 3.1, 4.8};
    print(filter(fractions, [](double x) { return x < 3.0; }));

    std::vector<std::string> words{"cat", "elephant", "dog", "owl"};
    print(filter(words, [](const std::string& s) { return s.size() <= 3; }));

    return 0;
}
```

`P` выводится компилятором из переданного предиката. Это может быть лямбда, функциональный объект или указатель на функцию.

---

### Задание 3 (2)

Ошибка в том, что аргумент `std::get<i>` должен быть известен **на этапе компиляции**. Переменная цикла `i` — обычная переменная времени выполнения, поэтому использовать её как шаблонный параметр нельзя.

Для кортежа фиксированного размера можно применить `std::apply`:

```cpp
#include <iostream>
#include <tuple>

int main() {
    std::tuple<int, int, double, double> t{1, 2, 3.5, 4.5};

    std::apply([](const auto&... values) {
        ((std::cout << values << ' '), ...);
    }, t);

    std::cout << '\n';

    return 0;
}
```

`std::apply` раскрывает элементы кортежа в вызов функции, а fold expression последовательно выводит их. Это решение работает в C++17.

---

### Задание 4 (2)

```cpp
std::vector<int> v(100);
std::vector v(100);
std::vector<int> v(100, 0);
std::vector v(100, 0);
```

В C++11 тип элемента `std::vector` необходимо указывать явно. Начиная с C++17, в некоторых случаях компилятор выводит его автоматически по аргументам конструктора (CTAD — class template argument deduction).

Во втором варианте тип элемента выводится как `int` из аргумента `100`. В четвёртом — также как `int` из двух целочисленных аргументов `100` и `0`. Варианты с явным `int` допустимы уже в C++11.

---

### Задание 5 (3)

Вектор содержит кортежи из марки, года, пробега и цены. Сортировка выполняется по четвёртому элементу кортежа — цене.

```cpp
#include <algorithm>
#include <fstream>
#include <iostream>
#include <string>
#include <tuple>
#include <vector>

using Car = std::tuple<std::string, int, int, int>;
// Марка, год выпуска, пробег, цена.

int main() {
    std::ifstream in("input.txt");
    std::ofstream out("output.txt");

    if (!in || !out) {
        std::cerr << "Не удалось открыть input.txt или output.txt\n";
        return 1;
    }

    int n;
    if (!(in >> n) || n < 0) {
        std::cerr << "Некорректное количество автомобилей\n";
        return 1;
    }

    std::vector<Car> cars;
    cars.reserve(static_cast<std::size_t>(n));

    for (int i = 0; i < n; ++i) {
        std::string brand;
        int year, mileage, price;

        in >> std::ws;
        if (!std::getline(in, brand) ||
            !(in >> year >> mileage >> price)) {
            std::cerr << "Некорректная запись автомобиля\n";
            return 1;
        }

        cars.emplace_back(brand, year, mileage, price);
    }

    std::sort(cars.begin(), cars.end(),
        [](const Car& a, const Car& b) {
            return std::get<3>(a) < std::get<3>(b);
        });

    out << cars.size() << '\n';
    for (const auto& car : cars) {
        out << std::get<0>(car) << '\n'
            << std::get<1>(car) << ' '
            << std::get<2>(car) << ' '
            << std::get<3>(car) << '\n';
    }
}
```

Пример входа:

```text
3
Toyota Corolla
2018 75000 1500000
Lada Vesta
2020 42000 900000
BMW 320
2017 98000 2100000
```

Пример выхода:

```text
3
Lada Vesta
2020 42000 900000
Toyota Corolla
2018 75000 1500000
BMW 320
2017 98000 2100000
```

---

### Задание 6 (3)

```cpp
#include <algorithm>
#include <iostream>
#include <vector>
#include <list>
#include <set>
#include <stdexcept>

template <typename T>
auto range(const T& container) {
    if (container.empty())
        throw std::invalid_argument("range: контейнер пуст");

    const auto bounds = std::minmax_element(
        container.begin(), container.end()
    );

    return *bounds.second - *bounds.first;
}

int main() {
    std::vector v1{1, 2, 3, 4, 5};
    std::vector v2{1.1, 2.2, 3.3, 4.4, 5.5};

    std::set s1{1, 2, 3, 4, 5};
    std::set s2{1.1, 2.2, 3.3, 4.4, 5.5};

    std::list l1{1, 2, 3, 4, 5};
    std::list l2{1.1, 2.2, 3.3, 4.4, 5.5};

    std::cout << range(v1) << ' ' << range(v2) << '\n';
    std::cout << range(s1) << ' ' << range(s2) << '\n';
    std::cout << range(l1) << ' ' << range(l2) << '\n';

    return 0;
}
```

---

### Задание 7 (3)

Обе функции реализуют быстрое возведение в натуральную степень: при чётном показателе квадрат основания возводится в степень, вдвое меньшую; при нечётном — результат дополнительно умножается на основание.

```cpp
#include <iostream>

// Показатель степени — non-type параметр шаблона.
template <int N, typename T>
constexpr inline T ipow(T x) {
    static_assert(N > 0, "N должен быть положительным");

    if constexpr (N == 1) {
        return x;
    } else if constexpr (N % 2 == 0) {
        return ipow<N / 2>(x * x);
    } else {
        return ipow<N / 2>(x * x) * x;
    }
}

// Показатель степени передаётся как обычный аргумент.
template <typename T>
constexpr inline T ipow_runtime(int n, T x) {
    if (n <= 0) {
        throw "Показатель степени должен быть положительным";
    }
    if (n == 1) {
        return x;
    } else if (n % 2 == 0) {
        return ipow_runtime(n / 2, x * x);
    } else {
        return ipow_runtime(n / 2, x * x) * x;
    }
}

int main() {
    std::cout << ipow<10>(2) << '\n';
    std::cout << ipow_runtime(10, 2) << '\n';

    constexpr int result = ipow<5>(3);
    std::cout << result << '\n';

    return 0;
}
```

**Сравнение функций**

- **Результат.** При одинаковом положительном `N` обе функции вычисляют одну и ту же степень. Для целых типов результат может переполниться, если не помещается в тип `T`.
- **Способ выполнения.** В первой функции `N` известен при компиляции. `if constexpr` отбрасывает ненужную ветвь, а вызовы с разными значениями `N` образуют разные инстанцирования шаблона. Во второй функции `n` — обычный параметр, поэтому условие проверяется во время выполнения.
- **Чем лучше вторая.** Показатель можно передать переменной, не требуется создавать отдельное инстанцирование для каждого значения степени.
- **Чем лучше первая.** Компилятор знает показатель заранее, может вычислить вызов на этапе компиляции (например, `constexpr`) и удалить неиспользуемые ветви.
- **Рекурсивны ли они?** Да, обе имеют рекурсивные вызовы. В первой рекурсия разворачивается при инстанцировании/компиляции, во второй — при выполнении программы. Это рекурсия с уменьшением показателя примерно вдвое, а не линейная рекурсия.

---

### Задание 8 **(3)**

*Запишите шаблонный класс* **numerator** *с одним шаблонным
параметром* **T**. 

*В классе должно быть одно открытое статическое поле*
```int count``` *и два скрытых поля* ```int id``` *и* ```T value```. 

*Поле* **id** *должно
хранить порядковый номер объекта. Первый созданный объект должен
получить номер 0, следующий — номер 1 и так далее.*

*Запишите методы для доступа к полям объекта и инициализирующий
конструктор с одним параметром типа* **T**. *В частности должен работать
следующий код.*
```
numerator x = 10 , y = 20;
std::cout << "x " << x.getid () << " " << x.getval() << std::endl;
std::cout << "y " << y.getid () << " " << y.getval() << std::endl;
std::vector<numerator<int>> v = {5, 4, 3, 2, 1};
```
*Для инициализации статического поля count после объявления класса
можно записать следующий код.*
```
template < typename T >
int numerator<T>::count = 0;
```
*В функции main создайте по нескольку объектов с несколькими
шаблонными параметрами. Проверьте, как работает нумерация. В
частности, является ли нумерация объектов с разными типами сквозной. Объясните результаты.*


## Дополнительные задания

### Задание 1 **(5)**

*Запишите шаблонную структуру* ```comparator<T>``` 
*со статическим методом* ```bool is_equal(const T& a, const T& b)```.

*Эта структура предназначена для проверки объектов на равенство.* 
*При этом для указателей она должна безопасно сравнивать значения на которые указывает указатель.*

*Требуется учитывать случай, когда один или оба указателя равны* **nullptr**.

*Задачу необходимо выполнить с использованием частичной специализации.*

### Задание 2 **(5)**

*Запишите шаблонный класс* ```triplex``` *(тройка) по аналогии с классом* ```std::pair``` *стандартной библиотеки.*

### Задание 3 **(10)**

*Запишите шаблонный класс* ```dictionary<Tkey, Tvalue>``` *(словарь), который в общем случае хранит пары в* ```std::vector<std::pair<key, value>>```.

* *Класс должен содержать методы* ```add(k, v)``` и ```find(k)```.

* *Добавьте специализацию* ```dictionary<int, Tvalue>``` *(фиксируем первый параметр как int, оставляя Tvalue шаблонным), где для быстрого доступа используется обычный массив или std::vector<Tvalue>> по индексу ключа.*

