n = int(input().strip())

arr = list(map(int,input().rstrip().split()))

n_1 = len(arr)
for i in range(n_1):
    min_index =i

    for j in range(i+1,n_1):
        if arr[j]<arr[min_index]:
            min_index=j

    arr[i],arr[min_index]=arr[min_index],arr[i]

for i in arr:
    print(i,end=' ')