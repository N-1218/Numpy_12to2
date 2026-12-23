import numpy as np
# arr=np.array([1,2,3,4,5,6,7,8,9,10,11,12])
# print(arr.shape)
# new=arr.reshape(6,2)
# print(new)
# print(new.shape)

# arr=np.array([1,2,3,4,5,6,7,8])
# # new=arr.reshape(2,2,2)# layer, row, col
# new= arr.reshape(4,-1)
# print(new)
# print(new.ndim)
# arr=np.array([[1,2,3,4],
#               [5,6,7,8]])
# new=arr.flatten()
# print(new)
# print(arr)

arr=np.array([1,2,3,4,5,6,7,8,9,10,11,12])
view=arr.view()
view[2]=100
arr[3]=400
print("view",view)
print("og",arr)
# copy=arr.copy()
# # copy[2]=100
# # arr[2]=100
# print("copy",copy)
# print("og", arr)

