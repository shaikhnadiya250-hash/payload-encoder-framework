import random


# Random Character Insertion
def random_insert(text):
    chars = "!@#$%^&*"
    result = ""

    for char in text:
        result += char + random.choice(chars)

    return result


# Character Splitting & Concatenation
def split_concat(text):
    return '" + "'.join(text)


# Reverse String
def reverse_text(text):
    return text[::-1]


# Escape Sequence Representation
def escape_sequence(text):
    result = ""

    for char in text:
        result += "\\x{:02x}".format(ord(char))

    return result


# Main Obfuscation Function
def obfuscate_payload(payload, method):

    if method == "random":
        return random_insert(payload)

    elif method == "split":
        return split_concat(payload)

    elif method == "reverse":
        return reverse_text(payload)

    elif method == "escape":
        return escape_sequence(payload)

    else:
        return payload