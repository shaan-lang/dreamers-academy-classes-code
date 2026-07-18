num_of_shop = int(input().strip())
price_of_drink= list(map(int,input().rstrip().split()))
price_of_drink.sort()
vasili_afford=int(input().strip())
prices_of_vasili = []
for i in range(vasili_afford):
    price = int(input().strip())
    prices_of_vasili.append(price)


counts = []
for j in prices_of_vasili:

    count = 0

    low = 0
    high = len(price_of_drink)-1

    while low<=high:
        mid = (low+high)//2

        if price_of_drink[mid]==j:
            count += 1
            high = mid-1

        elif price_of_drink[mid]<j:
            count += len(price_of_drink[low:mid+1])
            low = mid+1
            
            
        elif price_of_drink[mid]>j:
            high = mid-1

    counts.append(count)



for k in counts:
    print(k)