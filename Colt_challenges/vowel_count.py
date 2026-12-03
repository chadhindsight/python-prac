def vowel_count(str):
    lower_s = str.lower()
    return {letter: lower_s.count(letter) for letter in lower_s if letter in "aeiou"}