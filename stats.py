def get_total_words(text):
    word_count = len(text.split())
    return f"Found {word_count} total words"

def count_characters(text):
    characers = {
        'a': 0, 'b': 0, 'c': 0, 'd': 0, 'e': 0, 'f': 0, 'g': 0, 'h': 0, 'i': 0, 'j': 0,
        'k': 0, 'l': 0, 'm': 0, 'n': 0, 'o': 0, 'p': 0, 'q': 0, 'r': 0, 's': 0, 't': 0,
        'u': 0, 'v': 0, 'w': 0, 'x': 0, 'y': 0, 'z': 0
        }
    
    for char in text.lower():
        if char in characers:
            characers[char] += 1
    return characers

def sort_on(item):
    return item[1]

def sort_characters(character_dict):
    return sorted(character_dict.items(), key=sort_on, reverse=True)
