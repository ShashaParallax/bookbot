def get_num_words(path):
    with open(path) as f:
        return len(f.read().split())

    
def book_char_count(path):
    char_count = {}
    with open(path) as f:
        lower_case = f.read().lower()
    for character in lower_case:
        if character in char_count:
            char_count[character] += 1
        else:
            char_count[character] = 1
    return char_count


def dict_list(char_count_dict):
    char_count_dict_list = []
    for character in char_count_dict:
        char_count_dict_list.append({"name": character, "num": char_count_dict[character]})
    return char_count_dict_list


def sorted_dict_list(char_dict_list):
    def sort_on(items):
        return items["num"]
    
    char_dict_list.sort(reverse=True, key=sort_on)
    return char_dict_list


def final_message(char_num, location,  final_sorted_list):
    print("============ BOOKBOT ============")
    print(f"Analyzing book found at {location}...")
    print("----------- Word Count ----------")
    print(f"Found {char_num} total words")
    print("--------- Character Count -------")
    for character_dict in final_sorted_list:
        if character_dict["name"].isalpha():
            print(f"{character_dict["name"]}: {character_dict["num"]}")