##Binary search can be implemented in the following two ways:
#Iterative Binary search algorithm
#Recursive binary search algorithm
'''
def binarySearch(arr, x):
    low=0
    high =len(arr)-1
    while low <=high:

        mid=low+(high-low)//2
        #check if x is present at mid
        if arr[mid]==x:
            return mid

        #if x is greater, ignore the left half
        elif arr[mid]<x:
            low=mid+1

        #if x is smaller, ignore the right half
        else:
            high =mid-1


    ##if we reach here, then the element was not present
    return -1

if __name__=="__main__":
    arr=[2,3,4,10,40]
    x=10

    result = binarySearch(arr, x)
    if result != -1:
        print("Element is present at index", result)
    else:
        print("Element is not present in array")
'''

##Recursive binary search.It returns location of x in given array arr[low..high] is present, otherwise -1
'''
def binarySearch(arr, low, high, x):

    ##check base case
    if high >= low:

        mid=low+(high-low)//2

        #If element is present at the middle itself
        if arr[mid]==x:
            return mid
        
        ##If element is smaller than the mid, ingore right half
        elif arr[mid]>x:
            return binarySearch(arr, low, mid-1, x)

        ##else the elment can only be present in the right sub array

        else:
            return binarySearch(arr, mid+1, high,x)

    #element is not present in the array

    else:
        return -1

if __name__=="__main__":
    arr=[2,3,4,5,6,10,40]
    x=6

    result = binarySearch(arr,0,len(arr)-1, x)

    if result != -1:
        print("Element is present at index",result)
    else:
        print("Element not found in array")

'''
##linear search
def linearSearch(arr, x):
    n=len(arr)
    for i in range(0, n):
        if (arr[i]==x):
            return i

    return -1

my_list=[1,2,4,5,6,10]
x=10
result=linearSearch(my_list,x)
print(result)
