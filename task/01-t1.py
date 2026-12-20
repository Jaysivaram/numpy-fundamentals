import numpy as np

arr1 = np.array([1,2,3,4,5],'int16')

arr2 = np.array(
[[ 1,2,3, 4],
 [ 5,6,7,8],
 [ 9,10,11,12]])

arr3 = np.array([10, 20, 30, 40, 50, 60])


# Print:
# - array
# - number of dimensions
# - shape
# - size
# - data type


print("array: ", arr1, "number of dimentions: ",arr1.ndim,"Shape: ",arr1.shape, "Size of arrat: ",arr1.size,"Data Type Of array: ",arr1.dtype)


#Print
# - Reshape


print("Array Before Reshape: ",arr2,"Array After Reshape: ",arr2.reshape(1,12))


#Indexing & Slicing

# - 30
# - 60
# - [20, 30, 40]
# - [40, 50, 60]
# - Reverse the array


print("Zeroth Index: ", arr3[0], "Last Index: ",arr3[-1],"Slice One to Three: ",arr3[1:4],"Slice three to last: ",arr3[3:],"Reverse the Array: ",arr3[::-1])



a = np.array([1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12])

b = np.array([
    [10, 20, 30],
    [40, 50, 60]
])

c = np.array([1, 2, 3, 4, 5, 6])


print(a.reshape(3,4))

print(a.reshape(4,3))

print(a.reshape(2,2,3))

print(a.reshape(3,-1))

print(a.reshape(-1,2))


# problem 6 a has unmatched item for 5 rows so validation error will come


c.resize(3,3)

c.resize(2,2)

c.resize(2,4)

print(c)

# problem 10 modifify shape as new array and size modify size in same array and adding repeating elements if it missing

#pbm 11
d= np.arange(24).reshape(4,-1)

print(d)

#pbm 12 ( not able to solve)
print(d.reshape(-1))

#pbm 13

e = np.arange(12).reshape(2,2,3)

print(e)