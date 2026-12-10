# # 1. Write a program to create a 1D array.
# "  Use np.array() to create a numpy array from a python list   "
# import numpy as np
# arr = np.array([10,20,30,40,50])
# print(arr)


# # 2. Write a program to find the shape of a 2D array.
# "  Use .shape to get the number of rows and columns     "
# import numpy as np
# arr = np.array([[1,2,3],
#                 [4,5,6]]) 
# print(arr.shape)


# # 3. Write a program to find the dimension of an array.
# "   Use .ndim to get the number of dimensions    "
# import numpy as np
# arr = np.array([[1,2,3],
#                 [4,5,6]])
# print(arr.ndim)



# # 4. Write a numpy program to find the total number of elements in an array.
# "   use .size   "
# import numpy as np
# arr = np.array([[1,2,3],
#                 [4,5,6]])
# print(arr.size)



# # 5. write a numpy program to find the data type of array elements.
# "       Use .dtype.    "
# import numpy as np
# arr = np.array([10,20,30])
# print(arr.dtype)



# # 6. Write a program to create an array containing only zeros and ones.
# "    use np.zeros()  and np.ones()   "
# import numpy as np
# arr = np.zeros(5)
# arr1 = np.ones(5)
# print(arr)
# print(arr1)


# # 7. Write a numpy program to create an array from 1 to 10.
# "      use  np.arange()     "
# import numpy as np
# arr = np.arange(1,11)
# print(arr)




# # 8. write a numpy program to create even numbers from 2 to 20.
# "          use the step parameter in np.arange()       "
# import numpy as np
# arr = np.arange(2,21,2)
# print(arr)



# # 9. Write a program to create 5 equally spaced numbers between 0 and 10.
# "  use  np.linspace()     "
# import numpy as np
# arr = np.linspace(0,10,5)
# print(arr)




# # 10. Access second column 
# arr = np.array([[10, 20, 30], [40, 50, 60]])
# print(arr[:, 1])

"""                                         """


# 11. Write a program to access the third element of an array.
"   Use array indexing. index starts from 0.   "
import numpy as np
arr = np.array([10,20,30,40,50])
print(arr[2])


# 12. Write a program to access the element 6 from a 2D array.
"     Use row index amd column index "
import numpy as np
arr = np.array([[1,2,3],
                [4,5,6]])
print(arr[1,2])






# 13. Write a program to print elements from index 1 to 3.
"  Use slicing   "
import numpy as np
arr = np.array([10,20,30,40,50])
print(arr[1:4])




# 14. Write a program to print the first two columns of a 2D array.
" Use row and column slicing "
import numpy as np
arr = np.array([[1,2,3],
                [4,5,6]])
print(arr[:, :2])



# 15. Write a program to reshape a 1D array into a 2X3 array.
"    Use  .reshape()  "
import numpy as np
arr = np.array([1,2,3,4,5,6])
print(arr.reshape(2,3))



# 16. Write a program to convert a 2D array into a 1D aray.
"  Use  .flatten() "
import numpy as np
arr = np.array([[1,2],
                [3,4]])
print(arr.flatten())



# 17. Write a program to transpose a matrix.
"  use .t   "
import numpy as np
arr = np.array([[1,2,3],
                [4,5,6]])
print(arr.T)



# 18. Write a program to create a copy of an array.
"   use  .copy()   "
import numpy as np
arr = np.array([10,20,30])
new_arr = arr.copy()
arr[0] = 100
print(arr)
print(new_arr)



# 19. Write a program to create a view of an array.
"   use  .view()   "
import numpy as np
arr = np.array([10,20,30])
new_arr = arr.view()
arr[0] = 100
print(arr)
print(new_arr)




# 20. Write a program to find the minium and maximum values in an array.
"   use  .min() and max()    "
import numpy as np
arr = np.array([25, 10, 45, 5, 30])
print("Minimum: ", arr.min())
print("Maximum: ", arr.max())



# 21. Write a program to find the sum of all elements.
"   use .sum() to calculate the total of all elements.    "
import numpy as np
arr = np.array([10,20,30,40])
print(arr.sum())



# 22. Write a program to find the average of array elements.
"   use .means().     "
import numpy as np
arr = np.array([10,20,30,40,50])
print(arr.mean())



# 23. Write a program to find the mediam of an array.
"      use np.median()          "
import numpy as np
arr = np.array([30,50,10,20,40])
print(np.median(arr))




# 24. Write a program to calculate the standard deviation.
"        use np.std()         "
import numpy as np
arr = np.array([10,20,30,40,50])
print(np.std(arr))



# 25. Write a program to find the index of the maximum element and minimum index.
"         use  .argmax()            "
import numpy as np
arr = np.array([10,80,30,40,50])
print(arr.argmax())
print(arr.argmin())



# 26. Write a program to sort an array.
"    use np.sort()      "
import numpy as np
arr = np.array([40,10,30,20,50])
print(np.sort(arr))




# 27. Write a program to find the unique elements from an array.
"   Use np.unique()          "
import numpy as np
arr = np.array([1,1,2,2,2,3,4,5,5,6])
print(np.unique(arr))


# 28. Write a program to join the two arrays.
"   use np.concatenate()       "
import numpy as np
arr1 = np.array([1,2,3])
arr2 = np.array([4,5,6])
result = np.concatenate((arr1, arr2))
print(result)



# 29. Write a program to split an array into three equal parts.
"          Use np.splite().       "
import numpy as np
arr = np.array([1,2,3,4,5,6])
result = np.split(arr, 3)
print(result)




# 30. Add two arrays
a = np.array([1, 2, 3])
b = np.array([4, 5, 6])
print(a + b)


# 31. Write a program to insert 25 aat index 2.
" Use np.insert() to insert elements at a specified position."
import numpy as np
arr = np.array([10,20,30,40])
result = np.insert(arr, 2, 25)
print(result)




# 32. Write a program to delete the element at index 2.
import numpy as np
arr = np.array([10,20,30,40,50])
result = np.delete(arr, 2)
print(result)



# 33. Write a program to append an element to an array.
"   Use np.append()    "
import numpy as np
arr = np.array([10,20,30])
result = np.append(arr, 40)
print(result)


# 34. Write a program to repeat each element twice.
"    use np.repeat()       "
import numpy as np
arr = np.array([1,2,3])
result = np.repeat(arr, 2)
print(result)




# 35. Write a program to repeat the whole program array three times.
"           Use np.tile()           "
import numpy as np
arr = np.array([1,2,3])
result = np.tile(arr, 3)
print(result)




# 36. Write a program to resize an array to 8 elements.
" Use np.resize()   "
import numpy as np
arr = np.array([1,2,3])
result = np.resize(arr, 8)
print(result)



# 37. Write a program to print elements greater than 25.
"  Use boolean conditions to filter data             "
import numpy as np
arr = np.array([10,20,30,40,50])
print(arr[arr > 25])



# 38. write a program to access mulitple elements using index positions.
"   Use fancy indexing   "
import numpy as np
arr = np.array([10,20,30,40,50])
print(arr[[0,2,4]])


# 39. write a program to find the indices of elements greater than 25.
"   Use np.where()    "
import numpy as np
arr = np.array([10,20,30,40,50])
print(np.where(arr > 25))



# 40. Write a program to check whether any element is greater than 40 and whether all elements are greater than 5.
import numpy as np
arr = np.array([10,20,30,40,50])
print(np.any(arr > 40))
print(np.all(arr > 5))



# 41. Write a program to generate 5 random numbers between 0 and 1.
"    use np.random.rand()       "
import numpy as np
arr = np.random.rand(5)
print(arr)


# 42. Write a program to generate 5 random integers between 1 and 10.
"          use np.random.randint()          "
import numpy as np
arr = np.random.randint(1,11,5)
print(arr)



# 43. Write a program to add, subtract and multiply two matrices.
"        use the + - and np.matmul() or the @ operator.   "
import numpy as np
a = np.array([[1,2],
              [3,4]])
b = np.array([[5,6],
              [7,8]])
print(a + b)
print(a - b)
print(a @ b)



# 44. Write a program to find the dot profuct of two arrays.
"         use the np.dot()           "
import numpy as np
a = np.array([1,2,3])
b = np.array([4,5,6])
print(np.dot(a, b))



# 45. Write a program to create a 3x3 identity matrix.
"       use np.eye()       "
import numpy as np
arr = np.eye(3)
print(arr)



# 46. Write a program to calculate the determinant of a matrix.
"       use np.linalg.det()       "
import numpy as np
arr = np.array([[1,2],
                [3,4]])
print(np.linalg.det(arr))



# 47. write a program to find the inverse of a matrix.
"   use np.linalg.inv()      "
import numpy as np
arr = np.array([[1,2],
                [3,4]])
print(np.linalg.inv(arr))



# 48. Write a program to find the eigenvalues of a metrix.
" use np.linalg,eig()       "
import numpy as np
arr = np.array([[4,2],
                [1,3]])
values, vectors = np.linalg.eig(arr)
print(values, vectors)