#2. Write a program to accept array elements from user and write a quick sort function to sort the array elements  give in simple

def partiotion(arr,low,high):
    pivot=arr[low]
    i=low
    j=high

    while True:
        while i<=high and arr[i]<=pivot:
            i=i+1
        while arr[j]>pivot:
            j=j-1
        if i<j:
            arr[i],arr[j]=arr[j],arr[i] 
        else:
            arr[low],arr[j]=arr[j],arr[low]
            return j

def quick_sort(arr,low,high):
    if low<high:
        p=partiotion(arr,low,high)
        quick_sort(arr,low,p-1)
        quick_sort(arr,p+1,high)

# Main Program
arr = list(map(int, input("Enter elements: ").split()))
n = len(arr)

print("Before Sorting:", arr)

quick_sort(arr, 0, n - 1)

print("After Sorting:", arr)                     
