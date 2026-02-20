# import numpy as np

# arr = np.array((1, 2, 3, 4, 5))

# print(arr)
# import numpy as np
# arr=np.array([[[1,2,3,],[4,5,6],[7,8,9]]])
# print(arr)
# print(arr.ndim)
# import numpy as np
# arr=np.array([[[1,2,3],[4,5,6]]
#               ,[[11,7,12],[9,10,13]]])
# print(arr[1,0,1])
# import numpy as np
# arr=np.array([1.2,3.3],dtype='i')
# print(arr)
# print(arr.dtype)
# import numpy as np
# arr = np.array([[1,2,3,4,5,6,7,8],[9,4]])

# print(arr.shape)
# import numpy as np
# arr=np.array([[[12,23],[22,45]],[[6,6],[43,78,]]])
# for idx,i in np.ndenumerate(arr):
#     print(idx,i)
# import numpy as np

# arr1 = np.array([1, 2, 3])

# arr2 = np.array([4, 5, 6])

# arr = np.stack((arr1, arr2), axis=1)
# arr3=np.hstack((arr1,arr2))
# arr4=np.vstack((arr1,arr2))
# arr5=np.dstack((arr1,arr2))

# print(arr)
# print(arr3)
# print(arr4)
# print(arr5)
import numpy as np
arr=np.array([1,2,3,4,5,6,7,8,9])
arr_filter=arr%2==0
newarr=arr[arr_filter]
print(arr_filter)
print(newarr)