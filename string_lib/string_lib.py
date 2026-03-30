
def reverse(text):
    return text[::-1]

def count_words(text):
    return len(text.split())

def to_upper(text):
    return text.upper()

def to_lower(text):
    return text.lower()

def remove_spaces(text):
    return ' '.join(text.split())

def is_palindrome(text):
    clean_text = ''.join(text.lower().split())
    return clean_text == clean_text[::-1]