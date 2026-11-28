import numpy as np

def matrix_transpose(A: list) -> np.ndarray:
    """
    Returns the transposed matrix as a NumPy array.
    """
    # Write code here
    A = np.array(A)
    no_rows, no_cols = A.shape
    # Define transposed matrix A_T
    A_T = np.zeros((no_cols, no_rows))
    for i in range(0, no_rows):
        for j in range(0, no_cols):
            A_T[j][i] = A[i][j]
    return A_T
