def find_str(text: str, to_found: str) -> int:
    n = len(to_found)
    for i in range(len(text)):
        if to_found == text[i:i+n]:
            return i
    return -1

print(find_str('sdfgsf', 'gg'))

