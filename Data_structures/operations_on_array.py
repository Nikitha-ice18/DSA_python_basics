#operations on array
#Inserting an element at the beginning of the array

arr=[1,2,3,4,5]
element=0

print("Array before insertion")
for i in range(len(arr)):
    print(arr[i], end=" ")
print()


#Insert element at the beginning
arr.insert(2, element)

print("\nArray after insertion at the beginning")
for i in range(len(arr)):
    print(arr[i], end=" ")
print()

#using custom method to insert an element at the beginning of the array
#custom method means to insert an element at the beginning of an array, first shift all the elements of the array to the right by 1 index and after shifting insert the new element at 0th position.

arr=[10,20,30,40,0]
n=4
element=50

print("Array before insertion")
for i in range(len(arr)):
    print(arr[i], end=" ")
print()

#shifting elements to the right
for i in range(n-1,-1,-1):
    arr[i+1]=arr[i]

#insert the new element at the beginning

arr[0] = element

print("Array after insertion")
for i in range(n+1):
    print(arr[i], end=" ")
print()