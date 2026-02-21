"""
Программа для анализа оценок студента.
Демонстрирует использование переменных, операторов присваивания,
преобразования типов, условных операторов, циклов и функций.
"""


def calculate_average(grades: list[int]) -> float:
    """
    Функция вычисляет среднее значение списка оценок.
    """
    total: int = 0

    for grade in grades:
        total += grade  # оператор присваивания с добавлением

    average: float = total / len(grades)
    return average


def determine_result(average: float) -> str:
    """
    Функция определяет итоговую оценку по среднему баллу.
    """
    if average >= 4.5:
        return "Отлично"
    if average >= 3.5:
        return "Хорошо"
    if average >= 2.5:
        return "Удовлетворительно"
    return "Неудовлетворительно"


def main() -> None:
    """
    Основная функция программы.
    """
    grades: list[int] = []

    # Ввод количества оценок (преобразование типа)
    count: int = int(input("Введите количество оценок: "))

    # Цикл for
    for i in range(count):
        grade: int = int(input(f"Введите оценку {i + 1}: "))

        # Условный оператор
        if 1 <= grade <= 5:
            grades.append(grade)
        else:
            print("Некорректная оценка! Введите число от 1 до 5.")
            return

    average: float = calculate_average(grades)
    result: str = determine_result(average)

    print(f"Средний балл: {average:.2f}")
    print(f"Итог: {result}")


if __name__ == "__main__":
    main()
