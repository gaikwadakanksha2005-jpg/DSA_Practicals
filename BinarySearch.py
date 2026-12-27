def binary_search(arr,key):
    low=0
    high=len(arr)-1
    while low<=high:
        mid=(low+high)//2

        if arr[mid]==key:
            print("Found:",mid) 
            return mid
        elif arr[mid]<key:
            low=mid+1
        else:
            high=mid-1
    print("No Found") 
    return -1
arr=list(map(int,input("Enter Element: ").split()))
key=int(input("Enter key:"))
print("Result:",binary_search(arr,key))
