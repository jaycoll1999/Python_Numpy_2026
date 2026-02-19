import numpy as np

a=np.array([1,2,3,4,5,6]) #1D Dimesional Array
b=np.array([[1,2,3],[4,5,6]]) #2D Dimensional Array
c=np.array([
    [[1,2,3],[1,2,3]],
    [[1,2,3,],[4,5,6]]
    ])

print(a)  #it will print 1d array output
print(type(a))  #it will print type of array
print(a.dtype)  #it will print datatype of array
print(a.ndim)   #it will print which type of array type 1D

print(b)  #it will print 1d array output
print(type(b)) #it will print type of array
print(b.size) #it will print datatype of array
print(b.ndim) #it will print which type of array type 2D

print(c)   #it will print 1d array output
print(type(c)) #it will print type of array
print(c.dtype) #it will print datatype of array
print(c.ndim)  #it will print which type of array type 3D
