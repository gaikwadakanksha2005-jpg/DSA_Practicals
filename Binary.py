def binary_search(key,arr):
    low=0
    high=len(arr)-1
    while low<=high:
        mid=(low+high)//2

        if arr[mid]==key:
            return mid
        elif arr[mid]<key:
            low=mid+1
        else:
            high=mid-1
    print("Not Found")

arr=list(map(int,input("Enter Sorted Elements:").split()))
key=int(input("Enter Key:"))
print("Result:",binary_search(key,arr))    
