#operations on array
#Inserting an element at the beginning of the array

arr=[1,2,3,4,5]
element=0

print("Array before insertion")
for i in range(len(arr)):
    print(arr[i], end=" ")
print()


#Insert element at the beginning
arr.insert(0, element)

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

##Inserting an element at a given position in an array

def insertAtIIndex(arr, index, val):
    arr.insert(index, val)

if __name__== "__main__":
    arr=[1,2,3,4,5]
    index=3
    val=90

    insertAtIIndex(arr, index, val)

    print(*arr)


#Custom method to insert an element at a given position in an array

def insertAtIIndex(arr, index, val):
    arr.append(0) # Increase the size of the array by 1

    for i in range(len(arr) -1, index, -1):
        arr[i] = arr[i-1]

    arr[index] = val

if __name__=="__main__":
    arr=[1,2,3,4,5]
    index=2
    val=90

    insertAtIIndex(arr, index, val)
    print(*arr)

##Inserting an element at the end of the array

def insertAtEnd(arr, val):
    arr.append(val)

if __name__=="__main__":
    arr=[1,2,3,4,5]
    val=90

    print("Array before insertion:")
    print(*arr)

    insertAtEnd(arr, val)
    print("Array after insertion:")
    print(*arr)


