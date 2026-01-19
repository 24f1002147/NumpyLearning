#numpy 


import numpy as np 

#creating array from list 

array1d = np.array([1,2,3,4])
print("1d array",array1d)


array2d = np.array([[1,2,3,4],[3,4,5,6]])
print("2d array:",array2d)


#numpy array multiplication 


array = np.array([1,2,3])
multiplication = array * 2
print(multiplication)


import time 

start = time.time()

nparray = np.arange(100000) * 2
print("time taken: ", time.time() - start)



#creating various arrays 

zeroarray = np.zeros((3,4))
print(zeroarray)


ones = np.ones((2,2))
print(ones)


full = np.full((2,2),9)
print(full)


random = np.random.random((2,3))
print(random)


sequence = np.arange(1,10,2)
print(sequence)



#vector, matrix, tensor 


vector = np.array([1,2,3])
print("vector:",vector)


matrix = np.array([[1,2,3],[4,5,6]])
print("matrix:",matrix)

tensor = np.array([[[1,2],[2,4]],
                   [[5,6],[7,8]]])

print("tensor :",tensor)



#array properties

arr = np.array([[1,2,3],
                [4,5,6]])

print("shape:",arr.shape)
print("dimension",arr.ndim)
print("size",arr.size)
print("dtype",arr.dtype)



#array reshaping 

ar = np.arange(12)
print("original array : ",ar)

reshaped = ar.reshape((3,4))
print("reshaped:",reshaped)

flatten = reshaped.flatten()
print("flattened:",flatten)

#flatten returns a copy of the matrix meanwhile ravel returns the original matrix 
ravel = reshaped.ravel()
print("ravel:",ravel)

transpose = reshaped.T 
print("transposed:", transpose)


#array slicing 

slice = np.array([[1,2,3],
                  [4,5,6],
                  [7,8,9]])
print("specific element:", slice[1,2]) #output - 6
print("entire row:", slice[0])
print("entire column:",slice[:, 2])