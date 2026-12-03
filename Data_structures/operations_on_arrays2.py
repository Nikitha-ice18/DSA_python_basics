#Deleting an element from the beginning of an array
#Using built-In methods

arr=[12,13,14,15]

print("Array before deletion")
for i in range(len(arr)):
    print(arr[i], end=" ")
print()

#removing the first element
del arr[0]

print("Array after deletion")
for i in range(len(arr)):
    print(arr[i], end=" ")
print()

#Using custom methods

if __name__=="__main__":
    arr=[10,20,30,40]
    n=len(arr)

    print("Array before deletion")
    for i in range(n):
        print(arr[i], end=" ")
    print()

#shifting all the elements 1 position to the left
#starting from second element

for i in range(1, n):
    arr[i-1]=arr[i]

#Reduce the array size by 1
n-=1

print("Array after deletion")
for i in range(n):
    print(arr[i], end=" ")
print()

##Deleting an element from a given position in an array

arr2=[10,12,18,11]
pos=2

print("Array before deletion")
for num in arr2:
    print(num, end=" ")
print()

#Deleting the element at the specified position

del arr2[pos-1]

print("Array after deletion")
for num in arr2:
    print(num, end=" ")
print()

#custom method to delete

if __name__=="__main__":
    arr3=[10,20,30,40]
    n=len(arr3)
    pos=2

    print("Array before deletion")
    for i in range(n):
        print(arr3[i], end=" ")
    print()


    ##delete the element at the given position
    for i in range(pos,n):
        arr3[i-1]=arr3[i]

    if pos<=n:
        n-=1

    print("Array after deletion")
    for i in range(n):
        print(arr3[i], end=" ")
    print()


#Delete first occurrence of given element from an array

##using builtin methods
if __name__=="__main__":

    arr4=[10,20,20,20,30]
    ele=20

    print("Array before deletion")
    for i in range(len(arr4)):
        print(arr4[i], end=" ")
    print()

    #remove the element if it is present in array

    if ele in arr4:
        arr4.remove(ele)  

    print("Array after deletion")
    for i in range(len(arr4)):
        print(arr4[i], end=" ")
    print()

##custom method to remove the first occurrence

if __name__=="__main__":
    arr5=[10,20,20,30,40]
    n=len(arr5)
    ele2=20

    print("Array before deletion")
    for i in range(n):
        print(arr5[i], end=" ")
    print()

    found= False
    for i in range(n):

        ##If the element has been found previously
        ## shift the current element to the left
        if found:
            arr5[i-1]=arr5[i] 
            
        ##check if the current element is equal to the element to be removed
        elif arr5[i]==ele2:
            found = True

        ##if element was found, reduce the size of the array
    if found:
        n-=1

    print("Array after deletion")
    for i in range(n):
        print(arr5[i], end=" ")
    print()
        







