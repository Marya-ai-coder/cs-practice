import numpy as np

hours = np.arange(0,22,3)
line = np.linspace(0,1,5)
zeros = np.zeros(6)
unknown_table = np.full((2,3),-1)
indentity = np.eye(3)

print(hours)
print(hours.shape)
print(hours.ndim)
print(hours.size)
print(hours.dtype)

print(hours[2])
print(hours[-1])
print(hours[1:6])
print(hours[-1:0:-2])

temperatures = np.array([
    [12, 14, 13, 15],
    [11, 13, 16, 17],
    [10, 12, 15, 18],
])

print(temperatures)
print(temperatures.ndim)
print(temperatures.size)
print(temperatures[1][2])
print(temperatures[0])
print(temperatures[0:3,3])
print(temperatures[0:2,1:])
print(temperatures[0:2,1:3])
print(temperatures[0:2])
print(temperatures[:,1:3])

matrix = np.arange(1, 26).reshape(5, 5)

print(matrix[0:3])
print(matrix[0:3].shape)
print(matrix[3:])
print(matrix[3:].shape)
print(matrix[:,0:2])
print(matrix[:,0:2].shape)
print(matrix[1:4,2:5])
print(matrix[1:4,2:5].shape)
print(matrix[3:,3:])
print(matrix[3:,3:].shape)

changed_hours = hours.copy()
changed_hours[2:5] = 99
changed_hours[0::2] = -1

print(changed_hours)
print(hours)

# Copy - не меняет изначальные значения,
#а кописует их в новую ячейку памяти и
#две переменные становятся не зависимыми друг от друга

changed_matrix = matrix.copy()
changed_matrix[1] = 0
changed_matrix[:,4:] = -1
changed_matrix[1:4,1:4] = 100

print(changed_matrix)

numbers = np.arange(12)
table = numbers.reshape(3,4)
transposed = table.T

print(numbers)
print(table)
print(transposed)

#3*4 - т.к кол-во эл-ов кратно и 3 и 4
# 5 * 3 - ошбка т.к 12 не кратно 5
