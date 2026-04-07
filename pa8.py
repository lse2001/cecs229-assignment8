# Name: Lucas Seitz

import math


class Matrix:
    def __init__(self, rows=[]):
        """Initializes a Matrix with given rows (1 based indexing)
    :param rows: the list of rows for this Matrix object.
    """
        self.rows = rows

    def set_row(self, i, v):
        """Sets the i-th row to be the list v"""
        if len(v) != len(self.rows[0]):  # TODO check if row length is correct
            raise ValueError("ERROR: Incompatible row length.")
        else:
            # TODO: assign the vector to the row
            self.rows[i - 1] = v

    def set_col(self, j, u):
        """Sets the j-th column to be the list u."""
        if len(u) != len(self.rows):  # TODO check if column length is correct
            raise ValueError("ERROR: Incompatible column space.")
        else:
            # TODO: assign the vector to the column
            for i in range(len(self.rows)):
                self.rows[i][j - 1] = u[i]

    def set_entry(self, i, j, a):
        """Sets the ij-th entry to be a."""
        # TODO: assign the element to the specified location
        self.rows[i - 1][j - 1] = a

    def get_row(self, i):
        """Gets the ith row.
    :return: list of elements in the ith row of the matrix.
    """
        return self.rows[i - 1]  # TODO: return the specified row

    def get_col(self, j):
        """Gets the jth column.
    :return: list of elements in the jth column of the matrix.
    """
        col = []
        # TODO: populate list with correct elements
        for i in range(len(self.rows)):
            col.append(self.rows[i][j - 1])
        return col

    def get_element(self, i, j):
        """Gets the ijth element.
    :return: element at location ij in the matrix.
    """
        return self.rows[i - 1][j - 1]  # TODO: return the specified element

    def get_columns(self):
        """Gets the list of columns.
    :return: list of columns in the matrix.
    """
        cols = []
        # TODO: populate list with column vectors
        for j in range(len(self.rows[0])):
            col = []
            for i in range(len(self.rows)):
                col.append(self.rows[i][j])
            cols.append(col)
        return cols

    def get_rows(self):
        """Gets the list of rows.
    :return: list of rows in the matrix.
    """
        return self.rows  # TODO: return the list of row vectors

    def dim(self):
        """Gets the dimensions of the mxn matrix where m = number of rows, n = number of columns.
    :return: integer tuple - the dimensions of the matrix (m, n).
    """
        m = len(self.rows)  # TODO: find the number of rows
        n = len(self.rows[0])  # TODO: find the number of cols
        return (m, n)

    def get_diag(self):
        """Gets the main diagonal.
    :return: list of elements in the main diagonal of the matrix.
    """
        d = []

        # TODO: populate the list with the elements in the main diagonal starting from 1,1
        for i in range(min(len(self.rows), len(self.rows[0]))):
            d.append(self.rows[i][i])

        return d

    def __add__(self, other):
        """Overloads the + operator to support Matrix + Matrix
    """
        if not isinstance(other, Matrix):  # TODO: check other type
            raise TypeError(f"Matrix + {type(other)} is not supported.")

        if self.dim() != other.dim():  # TODO: check the matrix dimensions
            raise ValueError("Matrix dimension mismatch. Can not add matrices of different dimensions.")

        #  TODO: create a new matrix using matrix addition
        result = []
        for i in range(len(self.rows)):
            row = []
            for j in range(len(self.rows[0])):
                row.append(self.rows[i][j] + other.rows[i][j])
            result.append(row)

        return Matrix(result)  # TODO: return the resulting matrix

    def __sub__(self, other):
        """Overloads the - operator to support Matrix - Matrix
    """
        if not isinstance(other, Matrix):  # TODO: check other type
            raise TypeError(f"Matrix - {type(other)} is not supported.")

        if self.dim() != other.dim():  # TODO: check the matrix dimensions
            raise ValueError("Matrix dimension mismatch. Can not subtract matrices of different dimensions.")

        #  TODO: create a new matrix using matrix subtraction
        result = []
        for i in range(len(self.rows)):
            row = []
            for j in range(len(self.rows[0])):
                row.append(self.rows[i][j] - other.rows[i][j])
            result.append(row)

        return Matrix(result)  # TODO: return the resulting matrix

    def __mul__(self, other):
        """Overloads the * operator"""
        if isinstance(other, (int, float)):  # TODO: check if other is a scalar
            #  TODO: create a new matrix using scalar multiplication
            result = []
            for row in self.rows:
                result.append([val * other for val in row])
            return Matrix(result)  # TODO: return the resulting matrix

        elif isinstance(other, Matrix):  # TODO: check if other is a matrix
            if len(self.rows[0]) == len(other.rows):  # TODO: check the matrix dimensions
                #  TODO: create a new matrix using matrix multiplication
                result = []
                for i in range(len(self.rows)):
                    row = []
                    for j in range(len(other.rows[0])):
                        val = 0
                        for k in range(len(self.rows[0])):
                            val += self.rows[i][k] * other.rows[k][j]
                        row.append(val)
                    result.append(row)
                return Matrix(result)  # TODO: return the resulting matrix
            else:
                raise ValueError("Incompatible dimensions")
        else:
            raise TypeError(f"Matrix * {type(other)} is not supported")
        return

    def __rmul__(self, other):
        """Overloads the * operator to support Scalar * Matrix"""
        if isinstance(other, (int, float)):  # TODO: check if other is a scalar
            #  TODO: create a new matrix using scalar multiplication
            result = []
            for row in self.rows:
                result.append([other * val for val in row])
            return Matrix(result)  # TODO: return the resulting matrix
        else:
            raise TypeError(f" {type(other)} * Matrix is not supported")
        return

    def __eq__(self, other):
        """Overloads the == operator"""
        if not isinstance(other, Matrix):  # TODO: check if other is not a matrix
            return False
        return self.rows == other.rows  # TODO: return true if the matrices are the same

    def __str__(self):
        """String representation of a Matrix."""
        mat_str = ""
        for row in self.rows:
            mat_str += str(row) + "\n"
        return mat_str