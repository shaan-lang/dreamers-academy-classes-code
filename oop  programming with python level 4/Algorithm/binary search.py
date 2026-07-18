l = [1,2,3,4,5,6,7,8,90,100,600,679,703]

user = int(input("Enter an integer number to be searched:"))



def binarySearch(arr,target):

    arr.sort()

    low = 0
    high = len(arr)-1

    while low<=high:
        mid = (low+high)//2

        if arr[mid]==target:
            return 'Target found at index',mid
        elif arr[mid]>target:
            high = mid-1

        else:
            low = mid+1

    else:
        return "Target not found"
    


print(binarySearch(l,user))