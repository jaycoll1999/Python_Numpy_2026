import numpy as np

arr=np.array([1,2,3,4,5,6,7,8,9,10])
# using split() we split array according to user input

print(np.array_split(arr,3))

print(np.array_split(arr,2))

print(np.array_split(arr,4))