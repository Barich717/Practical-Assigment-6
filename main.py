import numpy as np
from dataclasses import dataclass
from typing import Optional

DEFAULT_ROWS = 3
DEFAULT_COLS = 3
RANDOM_MIN = 0
RANDOM_MAX = 100
REPLACE_THRESHOLD = 10
REPLACE_VALUE = 42


@dataclass
class AppState:
    rows: int = DEFAULT_ROWS
    cols: int = DEFAULT_COLS
    array: Optional[np.ndarray] = None


def read_int(prompt: str, min_value: int | None = None) -> int:
    while True:
        try:
            value = int(input(prompt))
            if min_value is not None and value < min_value:
                print(f"Значение должно быть не меньше {min_value}")
                continue
            return value
        except ValueError:
            print("Ошибка: введите целое число")


def read_choice(prompt: str, valid_choices: set[str]) -> str:
    while True:
        choice = input(prompt).strip().lower()
        if choice in valid_choices:
            return choice
        print(f"Неверный ввод. Допустимые варианты: {', '.join(sorted(valid_choices))}")


def read_size() -> tuple[int, int]:
    rows = read_int("Введите количество строк: ", min_value=1)
    cols = read_int("Введите количество столбцов: ", min_value=1)
    return rows, cols

def create_manual_array(rows: int, cols: int) -> np.ndarray:
    arr = np.zeros((rows, cols), dtype=int)
    for i in range(rows):
        for j in range(cols):
            arr[i, j] = read_int(f"Введите элемент [{i}][{j}]: ")
    print("Массив успешно создан")
    return arr


def create_random_array(rows: int, cols: int) -> np.ndarray:
    arr = np.random.randint(RANDOM_MIN, RANDOM_MAX + 1, size=(rows, cols))
    print("Массив успешно сгенерирован")
    return arr


def create_array_menu(rows: int, cols: int) -> Optional[np.ndarray]:
    while True:
        print("\nСоздание массива")
        print("1) Вручную")
        print("2) Автоматически (случайные числа от 0 до 100)")
        print("3) Назад")
        choice = read_choice("Выберите вариант: ", {"1", "2", "3"})
        if choice == "1":
            return create_manual_array(rows, cols)
        if choice == "2":
            return create_random_array(rows, cols)
        return None

def print_array(arr):
    if arr is None:
        print("\nМассив еще не создан")
    else:
        print("\nТекущий массив:")
        print(arr)

def replace_less_than(arr):
    result = arr.copy()
    result[result < REPLACE_THRESHOLD] = REPLACE_VALUE
    print(f"\nРезультат (элементы < {REPLACE_THRESHOLD} заменены на {REPLACE_VALUE}):")
    print(result)

def print_negative_indices(arr):
    indices = np.argwhere(arr < 0)
    print("\nИндексы отрицательных элементов:")
    if indices.size == 0:
        print("Отрицательных элементов нет.")
    else:
        for i, j in indices:
            print(f"[{i}][{j}]")

def print_row_col_sums(arr):
    print("\nСуммы по строкам:", arr.sum(axis=1))
    print("Суммы по столбцам:", arr.sum(axis=0))

def print_diagonals(arr):
    print("\nГлавная диагональ:", np.diag(arr))
    print("Побочная диагональ:", np.diag(np.fliplr(arr)))

def print_max_sum_column(arr):
    col_sums = arr.sum(axis=0)
    max_col_idx = int(np.argmax(col_sums))
    print(
        f"\nСтолбец с наибольшей суммой: индекс {max_col_idx} "
        f"(сумма = {col_sums[max_col_idx]})"
    )

def functions_menu(arr):
    if arr is None:
        print("\nСначала создайте массив")
        return

    actions = {
        "а": replace_less_than,
        "б": print_negative_indices,
        "в": print_row_col_sums,
        "г": print_diagonals,
        "д": print_max_sum_column,
    }

    while True:
        print("\nФункции")
        print("а) Заменить элементы меньше 10 числом 42")
        print("б) Напечатать индексы отрицательных элементов")
        print("в) Вычислить сумму элементов каждого столбца и строки")
        print("г) Напечатать главную и побочную диагонали")
        print("д) Найти столбец с наибольшей суммой элементов")
        print("е) Назад")

        choice = read_choice("Выберите пункт: ", {"а", "б", "в", "г", "д", "е"})
        if choice == "е":
            break
        actions[choice](arr)

def main_menu(state: AppState) -> None:
    while True:
        print("\nМЕНЮ")
        print(f"1. Ввод размера массива (текущий: {state.rows}x{state.cols})")
        print("2. Создание массива")
        print("3. Просмотр созданного массива")
        print("4. Выполнение функций")
        print("5. Выход")
        choice = read_choice("Выберите пункт меню: ", {"1", "2", "3", "4", "5"})
        if choice == "1":
            state.rows, state.cols = read_size()
            state.array = None
        elif choice == "2":
            new_array = create_array_menu(state.rows, state.cols)
            if new_array is not None:
                state.array = new_array
        elif choice == "3":
            print_array(state.array)
        elif choice == "4":
            functions_menu(state.array)
        elif choice == "5":
            print("Завершение работы")
            break

def main() -> None:
    main_menu(AppState())


if __name__ == "__main__":
    main()
