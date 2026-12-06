import numpy as np


def make_table(rows: int, columns: int) -> list[list[int]]:
    return np.arange(rows * columns).reshape(rows, columns).tolist()


def rectangle(matrix, row_start, row_stop, column_start, column_stop):
    return np.array(matrix)[row_start:row_stop, column_start:column_stop].tolist()


def replace_rectangle(matrix, row_start, row_stop, column_start, column_stop, value):
    result = np.array(matrix).copy()
    result[row_start:row_stop, column_start:column_stop] = value
    return result.tolist()


def matrix_vector_product(matrix, vector):
    return (np.array(matrix) @ np.array(vector)).tolist()


def matrix_multiply(left, right):
    return (np.array(left) @ np.array(right)).tolist()


def transpose_matrix(matrix):
    return np.array(matrix).T.tolist()


def solve_system(matrix, vector):
    a = np.array(matrix)
    b = np.array(vector)
    solution = np.linalg.solve(a, b)
    rounded = np.round(solution, 6)
    result = rounded.tolist()
    return result


def tensor_channel_mean(tensor):
    return np.array(tensor).mean(axis=-1).tolist()


def point_distance(first, second):
    a = np.array(first)
    b = np.array(second)
    diff = a - b
    length = np.linalg.norm(diff)
    as_float = float(length)
    result = round(as_float, 6)
    return result
