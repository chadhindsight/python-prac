# Write a function called list_check, which accepts a list and returns True if each value in the list is a list. Otherwise the function should return False.
def list_check(array):
    for item in array:
        if type(item) is not list:
            return False
    return True