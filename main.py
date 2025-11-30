import sys
from stats import get_total_words as get_num_words, count_characters as count_chars, sort_characters as sort_chars

book_path = sys.argv[1] if len(sys.argv) > 1 else None

def get_book_text(file_path):
    with open(file_path, "r") as file:
        return file.read()

def main(book_path):
    if not book_path:
        print("Usage: python3 main.py <path_to_book>")
        return sys.exit(1)
    else:
        book_text = get_book_text(book_path)
        print(get_num_words(book_text))
        sorted_chars = sort_chars(count_chars(book_text))
        print("\n".join(f"{char}: {count}" for char, count in sorted_chars))

main(book_path)