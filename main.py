import sys
from stats import get_num_words, book_char_count, dict_list, sorted_dict_list, final_message


def main():
    if len(sys.argv) == 2:
        total_char = get_num_words(sys.argv[1])
        char_num = book_char_count(sys.argv[1])
        num_dict_list = dict_list(char_num)
        sorted_num_dict_list = sorted_dict_list(num_dict_list)
        print(final_message(total_char, sys.argv[1], sorted_num_dict_list))
    else:
        print("Usage: python3 main.py <path_to_book>")
        sys.exit(1)


main()