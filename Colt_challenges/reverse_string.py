def reverse_string(input):
    # implement your function here
    rev = ""
    
    for char in input:
        rev = char + rev
    return rev 