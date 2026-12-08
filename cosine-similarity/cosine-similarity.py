import numpy as np

def cosine_similarity(a: list, b: list) -> float:
    """
    Returns the cosine similarity as a Python float.
    """
    norma = np.linalg.norm(a)
    if norma == 0:
        return 0.0
    normb = np.linalg.norm(b)
    if normb == 0:
        return 0.0

    dtp = np.dot(a,b)
    
    return dtp / (norma * normb)

    