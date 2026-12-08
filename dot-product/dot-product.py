import numpy as np

def dot_product(x: list, y: list) -> float:
    """
    Returns the dot product as a float.
    """
    # Write code here
    ret = 0
    for xi, yi in zip(x,y):
        ret += xi*yi
    
    return ret