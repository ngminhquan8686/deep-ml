def empirical_pmf(samples):
    """
    Given an iterable of integer samples, return a list of (value, probability)
    pairs sorted by value ascending.
    """
    res = []
    seen = set()
    for val in samples:
        if val not in seen:
            seen.add(val)
            prob = samples.count(val) / len(samples)
            res.append((val, prob))
    
    return res

