
import numpy as np


# 1. Adding a scalar to an array

a1 = np.array([[1, 2, 3],
               [4, 5, 6]])

# print(a1 + 10)


# 2. Adding two arrays with broadcasting

a2 = np.array([1, 2, 4])

a3 = np.array([[6, 7, 8],
               [2, 5, 7]])

# print(a2 + a3)


# 3. Broadcasting with multiplication

m = np.array([[1, 3],
              [2, 4]])

v = np.array([10, 20])

res = m * v

# print(res)


# 4. Broadcasting with real-world data

fd = np.array([[0.8, 2.9, 3.9],
               [52.4, 23.6, 36.5],
               [55.2, 31.7, 23.9],
               [14.4, 11.0, 4.9]])

cpg = np.array([9, 4, 4])

res = fd * cpg

# print(res)


# 5. Broadcasting with np.where()

ages = np.array([18, 45, 80, 16, 34, 20, 5, 2])

status = np.array(["Adult", "Minor"])

res = np.where(ages > 18, status[0], status[1])

# print(res)


# 6. Adding a column vector

temp = np.array([[30, 32, 34, 33, 31],
                 [25, 27, 29, 28, 26],
                 [20, 22, 24, 23, 21]])

corr = np.array([1.5, -0.5, 2.0])

res = temp + corr[:, np.newaxis]

# print(res)


# 7. Adding a row vector

a = np.array([[10, 20, 30],
              [40, 50, 60]])

v = np.array([1, 2, 3])

res = a + v

# print(res)


# 8. Subtracting column-wise mean

data = np.array([[10, 20],
                 [15, 25],
                 [20, 30]])

m = data.mean(axis=0)

res = data - m

# print(res)


# 9. Standardization

img = np.array([[100, 120, 130],
                [90, 110, 140],
                [80, 100, 120]])

m = img.mean(axis=0)
s = img.std(axis=0)

res = (img - m) / s

# print(res)


# 10. Broadcasting with different shapes

a = np.array([[1],
              [2],
              [3]])

b = np.array([10, 20, 30])

res = a + b

# print(res)


# 11. Broadcasting with division

prices = np.array([[100, 200, 300],
                   [400, 500, 600]])

discount = np.array([10, 20, 30])

res = prices - (prices * discount / 100)

# print(res)


# 12. Broadcasting with comparison

marks = np.array([[45, 60, 75],
                  [80, 35, 90],
                  [55, 70, 85]])

passing_marks = np.array([40, 50, 60])

res = marks >= passing_marks

# print(res)


# 13. Broadcasting with reshape

a = np.array([10, 20, 30, 40, 50, 60])

row = a.reshape(1, -1)
col = a.reshape(-1, 1)

# print(row.shape)
# print(col.shape)


# 14. Broadcasting with aggregation

sales = np.array([[100, 200, 300],
                  [150, 250, 350],
                  [200, 300, 400]])

avg = sales.mean(axis=0)

res = sales - avg

# print(res)


# 15. Broadcasting with multiple operations

quantity = np.array([[2, 3, 4],
                     [5, 6, 7]])

price = np.array([100, 200, 300])

res = quantity * price

total = res.sum(axis=1)

# print(res)
# print(total)


# Practice 1: Add 5 to every element

a = np.array([[10, 20, 30],
              [40, 50, 60]])

# Write your code below


# Practice 2: Multiply each column by 2, 3 and 4

a = np.array([[10, 20, 30],
              [40, 50, 60],
              [70, 80, 90]])

v = np.array([2, 3, 4])

# Write your code below


# Practice 3: Add different values to each row

a = np.array([[10, 20, 30],
              [40, 50, 60],
              [70, 80, 90]])

v = np.array([100, 200, 300])

# Write your code below


# Practice 4: Calculate total calories

food = np.array([[10, 20, 30],
                 [15, 25, 35],
                 [20, 30, 40]])

calories = np.array([9, 4, 4])

# Write your code below


# Practice 5: Subtract column-wise average

data = np.array([[10, 20, 30],
                 [20, 30, 40],
                 [30, 40, 50],
                 [40, 50, 60]])

# Write your code below


# Practice 6: Find values greater than the limits

marks = np.array([[45, 60, 75],
                  [80, 35, 90],
                  [55, 70, 85]])

limits = np.array([40, 50, 60])

# Write your code below


# Practice 7: Calculate product-wise revenue

quantity = np.array([[2, 3, 4],
                     [5, 6, 7],
                     [1, 2, 3]])

price = np.array([100, 200, 300])

# Write your code below


# Practice 8: Standardize the columns

data = np.array([[10, 20, 30],
                 [20, 40, 60],
                 [30, 60, 90]])

# Write your code below
