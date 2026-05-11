import re
import sys


sys.stdout.reconfigure(encoding="utf-8")


UKRAINIAN_ALPHABET = "абвгґдеєжзиіїйклмнопрстуфхцчшщьюя"
LATIN_ALPHABET = "abcdefghijklmnopqrstuvwxyz"
UKRAINIAN_ORDER = {letter: index for index, letter in enumerate(UKRAINIAN_ALPHABET)}
LATIN_ORDER = {letter: index for index, letter in enumerate(LATIN_ALPHABET)}


def get_word_category(word):
    """Повертає пріоритет слова для сортування."""
    clean_word = re.sub(r"^[^\w]+|[^\w]+$", "", word, flags=re.UNICODE)

    if not clean_word:
        return 2

    first_char = clean_word[0].lower()

    if first_char in UKRAINIAN_ALPHABET:
        return 0
    if first_char in LATIN_ALPHABET:
        return 1

    return 2


def sorting_key(word):
    """Ключ сортування: спочатку абетка, потім порядок літер у відповідній абетці."""
    cleaned = re.sub(r"^[^\w]+|[^\w]+$", "", word, flags=re.UNICODE).lower()
    category = get_word_category(word)
    letters_order = []

    for char in cleaned:
        if char in UKRAINIAN_ORDER:
            letters_order.append((0, UKRAINIAN_ORDER[char]))
        elif char in LATIN_ORDER:
            letters_order.append((1, LATIN_ORDER[char]))
        else:
            letters_order.append((2, ord(char)))

    return category, letters_order


def main():
    file_name = "input_text.txt"

    with open(file_name, "r", encoding="utf-8") as file:
        text = file.read()

    print("Початковий текст:\n")
    print(text)

    words = text.split()
    sorted_words = sorted(words, key=sorting_key)

    print("\nВідсортовані слова:\n")
    print(sorted_words)


if __name__ == "__main__":
    main()
