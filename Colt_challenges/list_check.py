# Write a function called list_check, which accepts a list and returns True if each value in the list is a list. Otherwise the function should return False.
def list_check(input_list):
    for item in input_list:
        if type(item) is not list:
            return False
    return True