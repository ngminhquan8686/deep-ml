def matrix_determinant_and_trace(matrix: list[list[float]]) -> tuple[float, float]:
    """
    Compute the determinant and trace of a square matrix.
    
    Args:
        matrix: A square matrix (n x n) represented as list of lists
    
    Returns:
        Tuple of (determinant, trace)
    """
    # Your code here
    n = len(matrix)
    trace = float(sum(matrix[i][i] for i in range(n)))
    A = [[float(val) for val in row] for row in matrix]
    det = 1

    for i in range(n):
        pivot_row = max(range(i, n), key= lambda r:abs(A[r][i]))

        if abs(A[pivot_row][i]) < 1e-12:
            return (0.0, trace)
        
        if pivot_row != i:
            A[pivot_row], A[i] = A[i], A[pivot_row]
            det = -det
        for j in range(i + 1, n):
            factor = A[j][i] / A[i][i]
            for k in range(i, n):
                A[j][k] -= factor * A[i][k]
        
        det *= A[i][i]
    
    return (det, trace)



