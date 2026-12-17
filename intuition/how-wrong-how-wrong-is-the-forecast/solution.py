import numpy as np
def wrongness(forecast, actual):
    # forecast, actual: temperatures, one per day
    # return how wrong the forecast was (0 = perfect)
    f = np.array(forecast)
    a = np.array(actual)
    return float(np.mean((f - a) ** 2))
