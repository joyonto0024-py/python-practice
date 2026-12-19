import numpy as np

# create arrays 
a = np.array([1, 2, 3, 4, 5])
b = np.linspace(0, 10, 5)

print("Array a:", a)
print("Array b:", b)

# Element_wise operation 
print("\na + b:", a + b)
print("a * b:",  a * b)

# Matrix operations 
matrix = np.array([[1, 2],[3, 4]])
print("\nMatrix:\n",matrix)
print("\nTranspose:\n",matrix.T)
print("Determinant:",np.linalg.det(matrix))
#Statistics
data = np.random.normal(loc=50,scale=10,size=1000)
print(f"\nMean: {data.mean():.2f}")
print(f"Std: {data.std():.2f}")
print(f"Min: {data.min():.2f}")
print(f"Max: {data.max():.2f}")
