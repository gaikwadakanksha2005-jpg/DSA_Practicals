#3. Write a program to accept array elements from user and perform following operations 
#a. Create Bubble_Sort Function to sort given array 

def bubble_sort(arr):
    n=len(arr)
    for i in range(n):
        for j in range(n-i-1):
            if arr[j]>arr[j+1]:
                arr[j],arr[j+1]=arr[j+1],arr[j]

    return arr

#main code
arr=list(map(int,input("Enter Elements: ").split())) 
print("Before Sorting:",arr)
bubble_sort(arr)
print("After Sorting :",arr)      


#b. Create Binary_Search  Function to search any elements in the data set

def binary_search(arr, key):
    low = 0
    high = len(arr) - 1

    while low <= high:
        mid = (low + high) // 2

        if arr[mid] == key:
            return mid
        elif arr[mid] < key:
            low = mid + 1
        else:
            high = mid - 1

    return -1

# Main Program
arr = list(map(int, input("Enter sorted elements: ").split()))
target = int(input("Enter element to search: "))

pos = binary_search(arr, target)

if pos != -1:
    print("Element", target, "found at index", pos)
else:
    print("Element", target, "not found")