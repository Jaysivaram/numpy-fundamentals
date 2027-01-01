import numpy as np

a = np.array([4, 8, 12])
b = np.array([2, 4, 6])



# print(f"Addition of Vector ${a+b}")

# print(f"Subtract of Vector ${b-a}")

# print(f"Multiply vector a by scalar 3.${a * 3}")

# print(f"Calculate the dot product of a and b. ${np.dot(a,b)}")

# print(f"Calculate the dot product manually using element-wise multiplication and np.sum() ${np.sum(a*b)}")


a1 = np.array([
    [2, 4],
    [6, 8]
])

b1 = np.array([
    [1, 3],
    [5, 7]
])


print(f"Calculate matrix addition. ${a1+b1}")

print(f"Calculate matrix subtraction (A - B).${a1-b1}")

print(f"Calculate element-wise multiplication. ${a1 * b1}")


print(f"Calculate matrix multiplication using @. ${a1 @ b1}")

print(f"Calculate the shape of both matrices. ${np.shape(a1),np.shape(b1)}")

