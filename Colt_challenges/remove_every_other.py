def remove_every_other(input_list):
    return [val for i,val in enumerate(input_list) if i % 2 == 0]