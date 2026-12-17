import numpy as np
def classify(point, known_points, labels):
    # point: a new fruit, [size, redness]
    # known_points: fruits you already know, one [size, redness] each
    # labels: their names, e.g. "apple"
    # return the label of the known fruit it's most like
    point = np.array(point)
    known_points = np.array(known_points)

    distances = np.linalg.norm(known_points - point, axis=1)

    nearest_index = np.argmin(distances)
    return labels[nearest_index]