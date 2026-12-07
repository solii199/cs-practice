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


