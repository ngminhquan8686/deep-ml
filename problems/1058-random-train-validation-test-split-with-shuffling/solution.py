import numpy as np

def random_split(data: np.ndarray, train_frac: float, validation_frac: float, seed: int = 123) -> list:
    """
    Randomly split a dataset into train, validation, and test subsets.
    """
    # Your code here
    n = data.shape[0]
    idx = np.random.default_rng(seed).permutation(n)
    s_data = data[idx]

    train_end = int(n * train_frac)
    validation_end = train_end + int(n * validation_frac)

    train = s_data[:train_end]
    validation = s_data[train_end:validation_end]
    test = s_data[validation_end:]
    
    return train, validation, test
