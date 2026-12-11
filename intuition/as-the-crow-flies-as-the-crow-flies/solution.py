def distance(a, b):
    # a, b: points as lists, e.g. [0, 0] and [3, 4]
    # return how far apart they are
    total = 0
    for a_c, b_c in zip(a, b):
        total += (a_c-b_c)**2
    return total**0.5
