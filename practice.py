import numpy as np
#1. How do you create a NumPy array from a list [1, 2, 3, 4, 5]?

import numpy as np

arr = np.array([1, 2, 3, 4, 5])
print(arr)

#2. What is the output of np.array([10, 20, 30, 40])[2]?

arr = np.array([10, 20, 30, 40])
print(arr[2])

#3. Create a NumPy array containing integers from 1 to 10.

arr = np.arange(1, 11)
print(arr)

#4. Create a NumPy array containing five zeros.

arr = np.zeros(5)
print(arr)

#5. Create a 3 × 3 NumPy array containing only ones.

arr = np.ones((3, 3))
print(arr)

#6. What is the shape of the given array?

arr = np.array([[1, 2, 3], [4, 5, 6]])
print(arr.shape)

#7. What is the number of dimensions?

arr = np.array([[1, 2], [3, 4], [5, 6]])
print(arr.ndim)

#8. Extract elements from index 1 to index 3.

arr = np.array([10, 20, 30, 40, 50])
print(arr[1:4])

#9. Multiply every element by 10.

arr = np.array([1, 2, 3, 4, 5])
print(arr * 10)

#10. Find sum, mean, maximum and minimum.

arr = np.array([12, 5, 8, 20, 15])

print("Sum:", np.sum(arr))
print("Mean:", np.mean(arr))
print("Maximum:", np.max(arr))
print("Minimum:", np.min(arr))

#11. Extract only even numbers.

arr = np.array([1, 2, 3, 4, 5, 6, 7, 8, 9, 10])
print(arr[arr % 2 == 0])

#12. Sort the array in ascending order.

arr = np.array([5, 2, 8, 1, 9, 3])
print(np.sort(arr))

#13. Find indices of elements greater than 50.

arr = np.array([10, 60, 30, 80, 45, 90])
print(np.where(arr > 50))

#14. Reshape the array into a 2 × 3 array.

arr = np.array([1, 2, 3, 4, 5, 6])
print(arr.reshape(2, 3))


#15. Perform addition, subtraction, multiplication and division.

a = np.array([1, 2, 3])
b = np.array([4, 5, 6])

print("Addition:", a + b)
print("Subtraction:", a - b)
print("Multiplication:", a * b)
print("Division:", a / b)

#16. Perform matrix multiplication.

a = np.array([[1, 2], [3, 4]])
b = np.array([[5, 6], [7, 8]])

print(np.dot(a, b))

#17. Find the transpose of the array.

arr = np.array([[1, 2, 3], [4, 5, 6]])
print(arr.T)

#18. Replace all values greater than 3 with 100.

arr = np.array([1, 2, 3, 4, 5])
arr[arr > 3] = 100

print(arr)