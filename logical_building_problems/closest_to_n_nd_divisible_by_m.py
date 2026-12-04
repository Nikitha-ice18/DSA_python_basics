def closestNumber(n, m):
    closest=0
    minDifference=float('inf')

    #check numbers around n
    for i in range(n -abs(m), n+abs(m)+1):
        if i%m==0:
            difference =abs(n-i)

            if (difference < minDifference or(difference == minDifference and abs(i) > abs(closest))):
                closest=i
                minDifference = difference


    return closest

if __name__=="__main__":
    n=13
    m=4

    print(closestNumber(n, m))
