a=[4,5,32,6,1,7]

def biggest(arr):
    largest = arr[0]
    for i in arr:
        if largest>i:
            largest = largest

        elif largest<i:
            largest=i


    return largest


print(biggest(a))