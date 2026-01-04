def get_num_words(text):
    words = text.split()
    return len(words)

def get_char_count(text):
    lower_text = text.lower()
    char_count = {}
    for c in lower_text:
        char = c
        if char not in char_count:
            char_count.update({char: 1})
        else:
            char_count[char] += 1

    return char_count

def sort_by(count):
    return count["num"]

def get_char_dict(text):
    char_count = get_char_count(text)
    char_dict_list = []

    for i in char_count:
        char_dict = {"char": i, "num": char_count[i]}
        char_dict_list.append(char_dict)
    char_dict_list.sort(reverse=True, key=sort_by)
    return char_dict_list
