import numpy as np

DEFAULT_ROWS = 3
DEFAULT_COLS = 3
RANDOM_MIN = 0
RANDOM_MAX = 100
REPLACE_THRESHOLD = 10
REPLACE_VALUE = 42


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


def input_size():
    rows = read_int("Введите количество строк: ", min_value=1)
    cols = read_int("Введите количество столбцов: ", min_value=1)
    return rows, cols

def create_array(rows, cols):
    while True:
        print("\nСоздание массива")
        print("1) Вручную")
        print("2) Автоматически (случайные числа от 0 до 100)")
        print("3) Назад")
        choice = read_choice("Выберите вариант: ", {"1", "2", "3"})
        if choice == "1":
            arr = np.zeros((rows, cols), dtype=int)
            for i in range(rows):
                for j in range(cols):
                    arr[i, j] = read_int(f"Введите элемент [{i}][{j}]: ")
            print("Массив успешно создан")
            return arr
        elif choice == "2":
            arr = np.random.randint(RANDOM_MIN, RANDOM_MAX + 1, size=(rows, cols))
            print("Массив успешно сгенерирован")
            return arr
        elif choice == "3":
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

def main():
    rows, cols = 3, 3
    arr = None
    while True:
        print("\nМЕНЮ")
        print(f"1. Ввод размера массива (текущий: {rows}x{cols})")
        print("2. Создание массива")
        print("3. Просмотр созданного массива")
        print("4. Выполнение функций")
        print("5. Выход")
        choice = read_choice("Выберите пункт меню: ", {"1", "2", "3", "4", "5"})
        if choice == "1":
            rows, cols = input_size()
            arr = None
        elif choice == "2":
            new_arr = create_array(rows, cols)
            if new_arr is not None: arr = new_arr
        elif choice == "3": print_array(arr)
        elif choice == "4": functions_menu(arr)
        elif choice == "5":
            print("Завершение работы")
            break
        else: print("Неверный ввод")

if __name__ == "__main__":
    main()
