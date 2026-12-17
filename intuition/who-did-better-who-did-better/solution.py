import numpy as np
def standout(score, class_scores):
    # score: one student's mark
    # class_scores: every mark in their class, theirs included
    # return how unusual it is: 0 = average, positive = above
    mean = np.mean(class_scores)
    std = np.std(class_scores)

    if std == 0:
        return 0.0

    return float((score - mean)) / std

