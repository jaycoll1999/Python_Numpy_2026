import numpy as np

info=np.array([1,"Jaycall",22.22,"Vikas",44.44,22,"Ram"])

#slicing in array using fecting multiple data at one time

# print(info[0:5]) #positive slicing
# print(info[0::]) #positive slicing
# print(info[0:6:2]) # step index jump 2

#Negative Slicing
print(info[-1:-7:-1])
print(info[-7::])  #Negative Slicing but print positive way

print(info[-1:-7:-2]) #jump step index 2