# #linear search

def linear_search(arr,key):
    for i in range(len(arr)):
        if arr[i]==key:
            return i 
    return -1
arr=list(map(int,input("Enter Elements:").split()))
key=int(input("Enter key:"))
print("Result:",linear_search(arr,key))


# #Binary Search
def binary(arr,key):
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

    print("not Found")
    return -1                

arr=list(map(int,input("Enter Elements:").split()))
key=int(input("Enter key:"))
print("Result:",binary(arr,key))    

# #bubble sort
def bubble(arr):
    n=len(arr)

    for i in range(n):
        for j in range(n-i-1):
            if arr[j]>arr[j+1]:
                arr[j],arr[j+1]=arr[j+1],arr[j]
    return arr

arr=list(map(int,input("Enter Elements:").split()))
print("Result:",bubble(arr))            


# #Merge Sort

def merge_sort(arr):
    if len(arr)<=1:
        return arr

    mid=len(arr)//2
    left=merge_sort(arr[:mid])
    right=merge_sort(arr[mid:])
    return merge(left,right)

def merge(left,right):
    result=[]
    i=j=0
    while i<len(left) and j<len(right):
        if left[i]<right[j]:
            result.append(left[i])
            i+=1
        else:
            result.append(right[j])
            j+=1

    result.extend(left[i:])
    result.extend(right[j:])
    return result 

arr=list(map(int,input("Enter Elements:").split()))
print("Result:",merge_sort(arr))           


#Quick Sort:
def partition(arr,low,high):
    pivot=arr[low]
    i=low
    j=high

    while True:
        while i<=high and arr[i]<=pivot:
            i+=1
        while arr[j]>pivot:
            j-=1

        if i<j:
            arr[i],arr[j]=arr[j],arr[i]
        else:
            arr[low],arr[j]=arr[j],arr[low]
            return j

def quick_sort(arr,low,high):
    if low<high:
        p=partition(arr,low,high)
        quick_sort(arr,low,p-1)
        quick_sort(arr,p+1,high)
arr=list(map(int,input("Enter Elements:").split()))
quick_sort(arr,0,len(arr)-1)
print(arr)                    


