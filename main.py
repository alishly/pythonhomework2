def clean_number(number: str) -> str:
    """
    Убирает из телефонного номера разрешенные разделители.

    :param number: телефонный номер в исходном виде
    :return: номер, состоящий только из цифр
    """
    allowed_symbols = " -()+"
    result = ""

    for symbol in number:
        if symbol.isdigit():
            result += symbol
        elif symbol not in allowed_symbols:
            raise ValueError("В номере есть недопустимый символ")

    return result

def is_correct_number(number: str) -> bool:
    """
    Проверяет количество цифр и первую цифру номера.

    :param number: очищенный номер
    :return: True, если номер подходит под условия задания
    """
    if len(number) == 10:
        return number[0] == "9"

    if len(number) == 11:
        return number[0] in "78"

    return False

def format_number(number: str) -> str:
    """
    Приводит телефонный номер к стандартному виду.

    :param number: очищенный и проверенный номер
    :return: номер в формате +7 (XXX) XXX-XX-XX
    """
    if len(number) == 10:
        return f"+7 ({number[:3]}) {number[3:6]}-{number[6:8]}-{number[8:]}"

    if number[0] == "8":
        number = "7" + number[1:]

    return f"+7 ({number[1:4]}) {number[4:7]}-{number[7:9]}-{number[9:]}"

test_numbers = [
    "+7 (916) 123-45-67",
    "8-916-123-45-67",
    "9161234567",
    "89161234567",
    "+7 916 123 45 67",
    "12345",
    "791612345678",
    12345678901,
    "abc"
]

correct_numbers = []

for number in test_numbers:
    try:
        number = clean_number(number)

        if is_correct_number(number):
            correct_numbers.append(format_number(number))
        else:
            correct_numbers.append("Некорректный номер")

    except (TypeError, ValueError):
        correct_numbers.append("Некорректный номер")

print(*correct_numbers, sep="\n")
