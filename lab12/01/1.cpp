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

    matrix operator+(const matrix& other) const {
        if (n != other.n)
            throw std::invalid_argument("Для сложения размеры матриц должны совпадать");

        matrix result(n);
        for (std::size_t i = 0; i < n; ++i)
            for (std::size_t j = 0; j < n; ++j)
                result.data[i][j] = data[i][j] + other.data[i][j];

        return result;
    }

    matrix operator*(const matrix& other) const {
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
matrix operator*(double number, const matrix& value) {
    return value * number;
}