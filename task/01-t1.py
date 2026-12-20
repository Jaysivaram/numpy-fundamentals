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

