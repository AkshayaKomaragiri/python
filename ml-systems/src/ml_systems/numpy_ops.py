import numpy as np;

## create an array, 1D
arr = np.array([1,2,3,4,5])

#0-D array
arr0 = np.array(42)

#3-D array
arr3 = np.array([[[1, 2, 3], [4, 5, 6]], [[1, 2, 3], [4, 5, 6]]])

#specify dimensions
arrn = np.array([1,2,3,4],ndmin=5)

# numbers in an array from 0 - 4
arr_arange = np.arange(5)

#numbers in range 10-14
arr_arange = np.arange(10,15)

# arange with a step (decrease with negative step, or partial with decimal)
arr_arange = np.arange(10,15, 2)

#arange in 2D
arr_arange = np.arange(6).reshape(2,3)

#negative slicing 
arr = np.array([1, 2, 3, 4, 5, 6, 7])

print(arr[-3:-1])

#copy vs view -- copy isn't affected by changes to original array
# changes to original reflected in view
#changes to view reflected in original

arr = np.array([1, 2, 3, 4, 5])
x = arr.copy()
y = arr.view()
arr[0] = 42

#print(x)
#print(y)

# x.base returns whether array x owns it's data. copy-None, view-original array

# reshape -- returns a view

arr = np.array([1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12])

newarr = arr.reshape(4, 3)
newarr = arr.reshape(2, 2, -1)

#flattening
newarr = arr.reshape(-1)

#transpose -- returns a view

arr = np.array([[1, 2, 3],
                [4, 5, 6]])
#print(arr.T)

#swap axes
arr = np.zeros((2, 3, 4))

newarr = np.swapaxes(arr, 0, 2)

#print(newarr.shape)

#iterating arrays

arr = np.array([[[1, 2], [3, 4]], [[5, 6], [7, 8]]])

for x in np.nditer(arr):
  print(x)

#arrays with different data types
arr = np.array([1, 2, 3])

for x in np.nditer(arr, flags=['buffered'], op_dtypes=[float]):
  print(x) 


#joining
arr1 = np.array([1,2,3])
arr2 = np.array([4,5,6])
arr = np.concatenate((arr1, arr2))

arr1 = np.array([[1, 2], [3, 4]])

arr2 = np.array([[5, 6], [7, 8]])

arr = np.concatenate((arr1, arr2), axis=1)

#print(arr)

#stacking
arr1 = np.array([1, 2, 3])

arr2 = np.array([4, 5, 6])

arr = np.stack((arr1, arr2), axis=1)


#broadcasting

points = np.array([[5, 8],
                   [9, 4]])
weights = np.array([2, 10])

#print(points * weights)

n = 10000
d = 128
rng = np.random.default_rng(42)
arr = rng.normal(loc=10.0, scale=5.0, size=(10_000, 128)).astype(np.float64)
n_rows, n_cols = arr.shape

#without broadcasting
# for x in range(n_cols):
#   mean = float(np.mean(arr[:,x]))
#   sd = float(np.std(np.mean(arr[:,x])))
#   for y in range(n_rows):
#     arr[x,y] = arr[x,y] + mean / sd

mean = arr.mean(axis=0)
std = arr.std(axis=0)
result = (arr-mean)/std
print("result", result)
print("NaN",np.isnan(result).any()) 

arr = rng.normal(loc=10.0, scale=5.0, size=(10_000, 128)).astype(np.float64)
k = 32
Q = arr[:k]               # (32, 128)
sim_block = Q @ arr.T
  
