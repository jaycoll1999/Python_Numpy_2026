import numpy as np

#find the present number from the array

num=np.array([10,20,20,30,40,30,20,10,50,60,30,70,80,50,70,30,80])

#find 30 number how many times occures in array
print(np.where(num==30))

#find 10 number how many times occures in array
print(np.where(num==10))

#find 40 number how many times occures in array
print(np.where(num==40))
