import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(__file__)))
import string_lib.string_lib as string_lib

def test_reverse():
    assert string_lib.reverse("hello") == "olleh"
    print("test_reverse пройден")

def test_count_words():
    assert string_lib.count_words("Hello world") == 2
    print("test_count_words пройден")

def test_to_upper():
    assert string_lib.to_upper("hello") == "HELLO"
    print("test_to_upper пройден")

def test_to_lower():
    assert string_lib.to_lower("HELLO") == "hello"
    print("test_to_lower пройден")

def test_remove_spaces():
    assert string_lib.remove_spaces("Hello   world") == "Hello world"
    print("test_remove_spaces пройден")

def test_is_palindrome():
    assert string_lib.is_palindrome("racecar") == True
    print("test_is_palindrome пройден")

def run_all_tests():
    print("Запуск тестов для string_lib.py")
    try:
        test_reverse()
        test_count_words()
        test_to_upper()
        test_to_lower()
        test_remove_spaces()
        test_is_palindrome()
        print("Все тесты пройдены успешно!")
    except AssertionError as e:
        print(f"Тест не пройден: {e}")
    except Exception as e:
        print(f" Ошибка: {e}")

if __name__ == "__main__":
    run_all_tests()