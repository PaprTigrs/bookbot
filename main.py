from stats import (
    get_num_words,
    get_char_count,
    get_char_dict,
)
import sys

def main():
    if len(sys.argv) != 2:
        print("Usage: python3 main.py <path_to_book>")
        sys.exit(1)
    else:
        book_path = sys.argv[1]
        content = get_book_text(book_path)
        num_words = get_num_words(content)
        char_sorted_list = get_char_dict(content)
        print("============ BOOKBOT ============")
        print("Analyzing book found at " + book_path + "...")
        print("----------- Word Count ----------")
        print(f"Found {num_words} total words")
        print("--------- Character Count -------")
        for i in char_sorted_list:
            char = i["char"]
            if char.isalpha():
                print(f"{char}: {i['num']}")
        print("============= END ===============")

def get_book_text(book):
    with open(book) as b:
        book_content = b.read()
    return book_content


main()