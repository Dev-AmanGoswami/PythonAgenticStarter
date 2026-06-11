mat = [[1, 2], [3, 4], [5, 6]]
copy_matrix = mat[:]
# copy_matrix[0][1] = 100

import copy
deep_copy_matrix = copy.deepcopy(mat)
deep_copy_matrix[0][1] = 50

print(mat)