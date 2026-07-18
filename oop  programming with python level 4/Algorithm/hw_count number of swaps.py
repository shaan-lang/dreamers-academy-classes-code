li=[4,3,6,3,4,5,6,2,3,4,6,8,8,4,6,3245,23453245,55,6546,564,635345,345,45,45,454,5,45,45,4,23423,4,5,4354,543,5345]

def bubbleSort(arr):
    n=len(arr)
    iterator=0

    for i in range(n):
        for k in range(n-i-1):
            if arr[k]>arr[k+1]:
                arr[k],arr[k+1]=arr[k+1],arr[k]
                iterator +=1


    return iterator,arr
    





print(bubbleSort(li))

