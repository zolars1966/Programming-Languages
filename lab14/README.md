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

### Задание 8 (3)

Статическое поле `count` принадлежит не всем специализациям сразу, а каждому типу `numerator<T>` отдельно. Поэтому нумерация начинается с нуля независимо для `int`, `double` и других типов.

```cpp
#include <iostream>
#include <vector>

template <typename T>
class numerator {
public:
    static int count;

private:
    int id;
    T value;

public:
    explicit numerator(const T& v)
        : id(count++), value(v) {}

    int getid() const {
        return id;
    }

    const T& getval() const {
        return value;
    }
};

template <typename T>
int numerator<T>::count = 0;

int main() {
    numerator<int> x = 10, y = 20;
    numerator<double> a = 1.5, b = 2.5;

    std::cout << "x " << x.getid() << " " << x.getval() << '\n';
    std::cout << "y " << y.getid() << " " << y.getval() << '\n';
    std::cout << "a " << a.getid() << " " << a.getval() << '\n';
    std::cout << "b " << b.getid() << " " << b.getval() << '\n';

    std::vector<numerator<int>> v{5, 4, 3, 2, 1};
    for (const auto& item : v) {
        std::cout << item.getid() << ':' << item.getval() << ' ';
    }
    std::cout << '\n';

    numerator<double> c = 3.5;
    std::cout << "c " << c.getid() << " " << c.getval() << '\n';

    return 0;
}
```

Нумерация **не сквозная**. `x` и `y` получают номера `0` и `1` в `numerator<int>`. Объекты `a` и `b` независимо получают `0` и `1` в `numerator<double>`. Элементы вектора продолжают счётчик специализации `numerator<int>`, а `c` продолжает счётчик `numerator<double>`. Причина — у каждой инстанциации шаблонного класса собственное статическое поле `count`.

---

## Дополнительные задания

### Задание 1 (5)

Общая версия сравнивает объекты напрямую. Частичная специализация для указателей проверяет `nullptr`, а если оба указателя ненулевые — сравнивает объекты, на которые они указывают.

```cpp
#include <iostream>
#include <string>

template <typename T>
struct comparator {
    static bool is_equal(const T& a, const T& b) {
        return a == b;
    }
};

template <typename T>
struct comparator<T*> {
    static bool is_equal(T* const& a, T* const& b) {
        if (a == nullptr || b == nullptr)
            return a == b;

        return *a == *b;
    }
};

int main() {
    std::cout << comparator<int>::is_equal(10, 10) << '\n';
    std::cout << comparator<std::string>::is_equal("cat", "cat") << '\n';

    int x = 7, y = 7, z = 9;
    int* px = &x;
    int* py = &y;
    int* pz = &z;
    int* pn = nullptr;

    std::cout << comparator<int*>::is_equal(px, py) << '\n'; // 1: значения равны
    std::cout << comparator<int*>::is_equal(px, pz) << '\n'; // 0
    std::cout << comparator<int*>::is_equal(px, pn) << '\n'; // 0
    std::cout << comparator<int*>::is_equal(pn, nullptr) << '\n'; // 1

    return 0;
}
```

Сравниваются именно значения по адресам, а не сами адреса. Два нулевых указателя равны; нулевой и ненулевой — нет. Разыменование выполняется только после проверки обоих указателей. Для обычных типов общая версия требует наличия оператора `==`.

---

### Задание 2 (5)

```cpp
#include <iostream>
#include <string>
#include <utility>

template <typename T1, typename T2, typename T3>
struct triplex {
    T1 first;
    T2 second;
    T3 third;

    triplex(const T1& a, const T2& b, const T3& c)
        : first(a), second(b), third(c) {}
};

template <typename T1, typename T2, typename T3>
auto make_triplex(T1 a, T2 b, T3 c) {
    return triplex<T1, T2, T3>(a, b, c);
}

int main() {
    auto item = make_triplex(42, std::string("answer"), 3.14);

    std::cout << item.first << '\n';
    std::cout << item.second << '\n';
    std::cout << item.third << '\n';

    triplex<int, double, char> another(5, 2.5, 'A');
    std::cout << another.first << ' '
              << another.second << ' '
              << another.third << '\n';

    return 0;
}
```

---

### Задание 3 (10)

```cpp
#include <iostream>
#include <vector>
#include <utility>
#include <optional>
#include <string>
#include <stdexcept>

// Общий случай: произвольный тип ключа.
template <typename Tkey, typename Tvalue>
class dictionary {
private:
    std::vector<std::pair<Tkey, Tvalue>> data;

public:
    void add(const Tkey& key, const Tvalue& value) {
        for (auto& item : data) {
            if (item.first == key) {
                item.second = value;
                return;
            }
        }
        data.emplace_back(key, value);
    }

    // Возвращает указатель на значение или nullptr, если ключ не найден.
    const Tvalue* find(const Tkey& key) const {
        for (const auto& item : data)
            if (item.first == key)
                return &item.second;

        return nullptr;
    }
};

// Частичная специализация: ключ всегда int.
template <typename Tvalue>
class dictionary<int, Tvalue> {
private:
    std::vector<std::optional<Tvalue>> data;

public:
    void add(int key, const Tvalue& value) {
        if (key < 0)
            throw std::out_of_range("Ключ не может быть отрицательным");

        const auto index = static_cast<std::size_t>(key);
        if (index >= data.size())
            data.resize(index + 1);

        data[index] = value;
    }

    const Tvalue* find(int key) const {
        if (key < 0)
            return nullptr;

        const auto index = static_cast<std::size_t>(key);
        if (index >= data.size() || !data[index].has_value())
            return nullptr;

        return &data[index].value();
    }
};

int main() {
    dictionary<std::string, int> general;
    general.add("one", 1);
    general.add("two", 2);
    general.add("one", 10); // Повторный ключ обновляет значение.

    if (const int* value = general.find("one"))
        std::cout << *value << '\n'; // 10

    if (general.find("missing") == nullptr)
        std::cout << "Ключ не найден\n";

    dictionary<int, std::string> indexed;
    indexed.add(2, "two");
    indexed.add(10, "ten");

    if (const std::string* value = indexed.find(10))
        std::cout << *value << '\n'; // ten

    if (indexed.find(3) == nullptr)
        std::cout << "Ключ 3 не найден\n";

    return 0;
}
```
