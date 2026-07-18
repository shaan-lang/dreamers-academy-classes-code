li = [15, 3, 99, -5, 22, 0, 7]
#we have to convert the list in ascending order

def bouble_sort(arr):

    n=len(arr)

    for i in range(n):
        for j in range(0,n-i-2):
            if arr[j]>arr[j+1]:
                arr[j],arr[j+1]=arr[j+1],arr[j]



    return(arr)


print(bouble_sort(li))
