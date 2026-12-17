import numpy as np
def min_max(x: list[float]) -> list[float]:
    """
    Perform Min-Max normalization to scale values to [0, 1].
    
    Args:
        x: A list of numerical values
    
    Returns:
        A new list with values normalized to [0, 1]
    """
    # Your code here
    arr = np.array(x, dtype=float)
    min_val = np.min(arr)
    max_val = np.max(arr)

    if max_val == min_val:
        return [0] * len(x)
    return (arr - min_val) / (max_val - min_val)
