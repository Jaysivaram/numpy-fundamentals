import numpy as np


a1 = np.array([[1,2,3],[4,5,6]])

# print(a1+10)


a2 = np.array([1,2,4])

a3 = np.array([[6,7,8],[2,5,7]])

# print(a2+a3)


a4 = np.array([18,45,80,16,34,20,5,2])

a5 = np.array(["Adult","Minor"])

res = np.where(a4 >18, a5[0],a5[1])

# print(res)

m = np.array([[1,3,],[2,4,]])
v = np.array([10,20])

res = m * v

# print(res)


fd = np.array([ [0.8, 2.9, 3.9],
                [52.4, 23.6, 36.5],
                [55.2, 31.7, 23.9],
                [14.4, 11.0, 4.9] ])

cpg = np.array([9, 4, 4])
res = fd * cpg
# print(res)


temp = np.array([ [30, 32, 34, 33, 31],
                  [25, 27, 29, 28, 26],
                  [20, 22, 24, 23, 21] ])

corr = np.array([1.5, -0.5, 2.0])
res = temp + corr[:, None]
# print(res)


img = np.array([ [100, 120, 130],
                 [90, 110, 140],
                 [80, 100, 120] ])

m = img.mean(axis=0)
s = img.std(axis=0)
res = (img - m) / s
# print(res)

import numpy as np

data = np.array([ [10, 20],
                  [15, 25],
                  [20, 30] ])

m = data.mean(axis=0)
res = data - m
print(res)