import numpy as np
data = np.array([1, 2, 3, 4, 5])
mean = np.mean(data)
median = np.median(data)
std = np.std(data)
data1 = np.array([9, 3, 56, 7, 7])
co = np.corrcoef(data, data1)[0,1]
print("mean =", mean)
print("median =", median)
print("stadard deviation =", std)
print("co =", co)