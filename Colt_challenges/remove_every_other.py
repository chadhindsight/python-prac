# Write a function called remove_every_other that accepts a list and returns a new list with every second value removed.
def remove_every_other(input_list):
    return [val for i,val in enumerate(input_list) if i % 2 == 0]