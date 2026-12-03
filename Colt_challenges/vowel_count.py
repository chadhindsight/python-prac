# Write a function called vowel_count that accepts a string and returns a dictionary with the keys as the vowels and values as the count of times that vowel appears in the string.
def vowel_count(str):
    lower_s = str.lower()
    return {letter: lower_s.count(letter) for letter in lower_s if letter in "aeiou"}