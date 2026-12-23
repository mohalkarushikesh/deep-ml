import numpy as np 

def spread(values):
    # values: a list of numbers
    # return how spread out they are (0 if all the same)

    # 1. Find the centre 
    centre = sum(values) / len(values)

    # 2. Measure the each values squared gap from the centre and average them
    squared_gap = [(x - centre) ** 2 for x in values]
    variance = sum(squared_gap) / len(values)

    # 3. Take the squared root to bring it back to original value
    return variance**0.5 
