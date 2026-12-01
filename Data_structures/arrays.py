#An array is a collection of items stored at contiguous memory locations. The idea is to store multiple items of the same type together. This makes it easier to calculate the position of each element by simply adding an offset to a base value, i.e., the memory location of the first element of the array (generally denoted by the name of the array).
#arrays are used to build other data structures such as lists, heaps, hash tables, deques, queues, stacks, strings, bit arrays, and so on.

#Array element: An individual item stored in the array
#Array index: A unique identifier for each element in the array, used to access the element

#Types of arrays:
#1. Fixed-size arrays: The size of the array is defined at the time of creation and cannot be changed later.
#2. Dynamic arrays: The size of the array can be changed during runtime, allowing for the addition or removal of elements.

#creating a fixed size array

import array
arr = [0]*5  # creates an array of size 5 with all elements initialized to 0

#storing values in the array
for i in range(5):
    arr[i] = i+1  # storing values 1 to 5 in the array

print("Array elements are:", arr)  # prints the array elements

#Creating a dynamic array 
arr = []  # creates an empty dynamic array

# adding elements
arr.append(10)
arr.append(20)
arr.append(30)

#printing array elements
print("Array elements are:", arr)  # prints the array elements

#removing th last element
arr.pop()  # removes the last element (30) from the array
print("Array elements after removing the last element are:", arr)  # prints the array elements

#ON THE BASIS OF DIMENSIONS:

#1. One-dimensional arrays: A linear array where elements are stored in a single row or column.
#2. Two-dimensional arrays: A matrix-like structure where elements are stored in rows and columns

#creating a one-dimensional array
one_d_array = [1, 2, 3, 4, 5]

#creating a two-dimensional array
two_d_array = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
print("One-dimensional array:", one_d_array)  # prints the one-dimensional array
print("Two-dimensional array:", two_d_array)  # prints the two-dimensional array


#Traversal in Array:Trversal is the process of accessing each element of the array exactly once so that it can be processed. The traversal can be done using loops.

#Types of Traversal:
#1. Linear Traversal: Accessing each element of the array in a sequential manner.


arr=[1,2,3,4,5]

print("Linear Traversal of the array: ",end=" ")
for  i in arr:
    print(i, end=" ")  # prints each element of the array in a linear manner
print()  # for new line


#2. Reverse Traversal: Accessing each element of the array in reverse order.
arr=[1,2,3,4,5]

print("Reverse Traversal of the array: ",end=" ")
for i in range(len(arr) -1,-1,-1): # traversing the array in reverse order
    print(arr[i], end=" ")
print()  # for new line

#methods of Traversal:
#1, using while loop

arr=[10,20,30,40,50]
n=len(arr)
i=0
print("Traversal using while loop: ",end=" ")
while i <n:
    print(arr[i], end=" ")
    i+=1
print()

#2.using foreach loop

arr=[10,20,30,40,50]
print("Traversal using foreach loop: ",end=" ")
for value in arr:
    print(value, end=" ")
print()

#Application of arrays:
#1.searching: Arrays can be used to implement searching algorithms like linear search and binary search.

arr=[10,20,30,40,50]
target=5
found = False

#Linear search
for i in range(len(arr)):
    if arr[i]==target:
        found = True
        break

if found:
    print("Element found!")
else:
    print("Element not found!")


#Modifying elements

arr=[10,20,30,40,50]

for i in range(len(arr)):
    arr[i]+=5

#modified array
print("Modified aray:", end=" ")
for num in arr:
    print(num, end=" ")
print()

