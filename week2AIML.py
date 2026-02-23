import numpy as np
import pandas as pd


# ================= SECTION A =================
# Creating NumPy Arrays

print("\n1) Create array from 10 to 50")
arr_values = np.arange(10, 51)
print(arr_values)

print("\n2) Generate 10 evenly spaced numbers between 0 and 1")
even_numbers = np.linspace(0, 1, 10)
print(even_numbers)

print("\n3) Create 4x4 identity matrix")
identity_mat = np.eye(4)
print(identity_mat)


# ================= SECTION B =================
# Reshaping and Random Numbers

print("\n4) Create 3x4 matrix from 1 to 12")
matrix = np.arange(1, 13).reshape(3, 4)
print(matrix)

print("\n5) Generate random numbers (2x3)")
random_array = np.random.random((2, 3))
print(random_array)


# ================= SECTION C =================
# Array Operations

array_a = np.array([5, 10, 15])
array_b = np.array([2, 4, 6])

print("\n6) Element-wise multiplication")
print(array_a * array_b)

print("\n7) Divide array_a by 5")
print(array_a / 5)

print("\n8) Square root of elements in array_b")
print(np.sqrt(array_b))


# ================= SECTION D =================
# Statistical Functions

sample_data = np.array([12, 18, 25, 30, 45])

print("\n9) Mean value:", np.mean(sample_data))
print("10) Median value:", np.median(sample_data))
print("11) Standard deviation:", np.std(sample_data))


# ================= SECTION E =================
# Pandas DataFrame

print("\n12) Create DataFrame")

data_dict = {
    "Name": ["Ravi", "Anu", "Kiran", "Megha"],
    "Marks": [85, 90, 78, 88],
    "Grade": ["A", "A+", "B+", "A"]
}

df = pd.DataFrame(data_dict)
print(df)

print("\n13) Display first two rows")
print(df.head(2))

print("\n14) Students scoring above 80")
print(df[df["Marks"] > 80])