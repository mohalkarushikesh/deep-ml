import math 

def distance(a, b):
    # a, b: points as lists, e.g. [0, 0] and [3, 4]
    # return how far apart they are
    squared_diff = [(x - y) ** 2 for x, y in zip(a, b)]
    return math.sqrt(sum(squared_diff))
    
