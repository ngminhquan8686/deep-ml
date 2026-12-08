def calculate_matrix_mean(matrix: list[list[float]], mode: str) -> list[float]:
    res = []
    if mode == "column":
        for j in range(len(matrix[0])):
            mean = sum(matrix[i][j] for i in range(len(matrix)) ) / len(matrix)
            res.append(mean)
    else:
        for i in range(len(matrix)):
            mean = sum(matrix[i][j] for j in range(len(matrix[0]))) / len(matrix[0])
            res.append(mean)
    
    return res