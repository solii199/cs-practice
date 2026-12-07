import numpy as np


def make_table(rows, columns):
    numbers = np.arange(rows * columns)
    table = numbers.reshape(rows, columns)
    return table.tolist()


def rectangle(matrix, row_start, row_stop, column_start, column_stop):
    table = np.array(matrix)
    part = table[row_start:row_stop, column_start:column_stop]
    return part.tolist()


def replace_rectangle(matrix, row_start, row_stop, column_start, column_stop, value):
    table = np.array(matrix).copy()
    table[row_start:row_stop, column_start:column_stop] = value
    return table.tolist()


def matrix_vector_product(matrix, vector):
    a = np.array(matrix)
    b = np.array(vector)
    result = a @ b
    return result.tolist()


def matrix_multiply(left, right):
    a = np.array(left)
    b = np.array(right)
    result = a @ b
    return result.tolist()


def transpose_matrix(matrix):
    table = np.array(matrix)
    transposed = table.T
    return transposed.tolist()


def solve_system(matrix, vector):
    a = np.array(matrix)
    b = np.array(vector)
    x = np.linalg.solve(a, b)
    rounded = np.round(x, 6)
    return rounded.tolist()


def tensor_channel_mean(tensor):
    arr = np.array(tensor)
    mean_arr = arr.mean(axis=-1)
    return mean_arr.tolist()


def point_distance(first, second):
    p1 = np.array(first)
    p2 = np.array(second)
    distance = np.linalg.norm(p1 - p2)
    return round(float(distance), 6)
