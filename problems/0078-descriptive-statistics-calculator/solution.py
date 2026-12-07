import numpy as np

def descriptive_statistics(data: list | np.ndarray) -> dict:
    """
    Calculate various descriptive statistics metrics for a given dataset.
    
    Args:
        data: List or numpy array of numerical values
    
    Returns:
        Dictionary containing mean, median, mode, variance, standard deviation,
        percentiles (25th, 50th, 75th), and interquartile range (IQR)
    """
    # Your code here
    n = len(data)
    mid = n // 2
    sorted_data = sorted(data)
    res = {}


    res['mean'] = sum(data) / n

    def get_median(arr):
        m = len(arr)
        mid = m // 2
        return float((arr[mid - 1] + arr[mid]) / 2 if m % 2 == 0 else arr[mid])

    res['median'] = get_median(sorted_data)

    data_list = list(data)
    res['mode'] = max(sorted(set(data_list)), key=data_list.count)
    res['variance'] = sum((x - res['mean'])**2 for x in data ) / n
    res['standard_deviation'] = res['variance'] ** 0.5

    def get_percentile(arr, p):
        pos = (p / 100) * (len(arr) - 1)
        lo = int(pos)
        hi = min(lo + 1, len(arr) - 1)
        frac = pos - lo
        return float(arr[lo] + frac * (arr[hi] - arr[lo]))

    res['25th_percentile'] = get_percentile(sorted_data, 25)
    res['50th_percentile'] = res['median']
    res['75th_percentile'] = get_percentile(sorted_data, 75)
    res['interquartile_range'] = res['75th_percentile'] - res['25th_percentile']

    return res
