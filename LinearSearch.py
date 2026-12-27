def linear_search(arr,key):
    for i in range(len(arr)):
        if arr[i]==key:
            print("Found:",i)
            return i
    print("Not found")
    return -1
arr=list(map(int,input("Enter Element:").split()))
key=int(input("Enter key:"))
print("Result:",linear_search(arr,key))    