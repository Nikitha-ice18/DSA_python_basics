##Removing all occurrences of an element in an array

from typing import List

def remove_element(arr:List[int], ele: int)-> int:
    k=0
    for i in range(len(arr)):
        if arr[i]!=ele:
            arr[k], arr[i]=arr[i], arr[k]
            k+=1
    return k

def main():
    arr=[0,1,2,3,0,2,2,4,2]
    ele=2
    print(remove_element(arr, ele))

if __name__=="__main__":
    main()


##Removing element from the end of an array
arr2=[10,20,30,40]

print("Array before deletion")
for ele in arr2:
    print(ele, end=" ")
print()

##Remove the last element from the array
arr2.pop()    #here pop removes the last element from the array

print("Array after deletion")
for ele in arr2:
    print(ele, end=" ")

print()

#Using custom method to remove the last element
if __name__=="__main__":
    arr3=[10,20,30,40]
    n=len(arr3)

    print("Array before deletion")
    for i in range(n):
        print(arr3[i], end=" ")
    print()
#Reduce the array size by one
    n-=1

    print("Array after deletion")
    for i in range(n):
        print(arr3[i], end=" ")
    print()