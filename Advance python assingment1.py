'''Arrays Problems:

1. Reverse an Array
2. Find the Maximum & Minimum Element
3. Find the Sum of Elements
4. Find the Second Largest Element
5. Count Frequency of Elements
6. Check if Array is Sorted
7. Rotate Array by k Positions: Rotate the array to the right by k positions.
8. Find Pair with Given Sum: Find a pair of elements that adds up to a target sum.
9. Remove Duplicates from Array: Remove duplicates from the array while maintaining order.
10. Merge Two Sorted Arrays
11. Remove given Element from Array
12. Find the Missing Number: Find the missing number in an array of size n containing numbers from 1 to n.
13. Find Duplicates in an Array
14. Find Intersection of Two Arrays: Find the common elements between two arrays.
15. Find Union of Two Arrays
16. Check if Two Arrays Are Equal: if two arrays contain the same elements
17. Find the Leader Elements: An element is a leader if it is greater than all elements to its right.
18. Move Zeroes to End: Move all zeroes in an array to the end while maintaining the order of non-zero elements.
19. Find Subarray with Given Sum.
20. Rotate Array to the Left by k Positions
21. Find the Kth Smallest Element
22. Find All Subarrays
23. Maximum Sum Subarray (Kadane's Algorithm)
24. Rearrange Array Alternately: Rearrange an array such that elements alternate between the largest and smallest.
25. Find Majority Element: Find the element that appears more than n/2 times.
26. Find Peak Element: A peak element is greater than its neighbors. Find one such element.
27. Find the First Missing Positive: Find the smallest positive integer missing in the array.
28. Sort an Array of 0s, 1s, and 2s: Sort an array consisting of only 0s, 1s, and 2s.
29. Find the Longest Consecutive Sequence: Find the length of the longest consecutive sequence of integers.
30. Product of Array Except Self
Given an array, return a new array where each element is the product of all elements except itself.
Do not use division.

Input: [1,2,3,4]
Output: [24,12,8,6]
31. Find Equilibrium Index: Find an index such that sum of elements on left = sum on right.
32. Find Maximum Product Pair: Find two elements whose product is maximum.
33. Find Maximum Difference (j > i)'''
'''que 1 reverse an array'''
n=int(input("eneter number of elements"))
arr=[]
for i in range(n):
    arr.append(int(input("enter element")))
left=0
right=n-1
while left<right:
    arr[left],arr[right]=arr[right],arr[left]
    left+=1
    right-=1
print("reversed array:",arr)


'''que2 maximum and minimum elements'''
n=int(input("enter total no. of elements"))
arr=[]
for i in range(n):
    arr.append(int(input("eneter element")))
minimum=arr[0]
maximum=arr[0]
for i in range(1,n):
               if arr[i]>maximum:
                   maximum=arr[i]
               if arr[i]<minimum:
                   minimum=arr[i]
print("minimum array=",minimum)
print("maximum array=:",maximum)


'''que3 find sum of elements'''
n=int(input("enter number of elements"))
arr=[]
for i in range(n):
    arr.append(int(input("eneter element")))
total=sum(arr)
print("sum of array is",total)


'''que4 second largest element'''
n=int(input("enter total number of elements"))
arr=[]
for i in range(n):
    arr.append(int(input("enter element")))
arr.sort()
print(arr[-2],"is the second largest element")

'''que5 count frequency of element'''

n=int(input("enter total number of elements"))
arr=[]
for i in range(n):
    arr.append(int(input("enter element")))
freq={}
for num in arr:
    if num in freq:
        freq[num]+=1
    else:
        freq[num]=1
for key in freq:
    print(key,"occurs",freq[num],"times")


'''que6 check if array is sorted'''

n=int(input("enter total number of elements"))
arr=[]
for i in range(n):
    arr.append(int(input("enter element")))
if arr==arr.sort():
    print("the given yes array is sorted")
else:
    print("no the array is not sorted")

'''que7 rotate the array by k position:to right by k postion'''

n=int(input("enter total number of elements"))
arr=[]
for i in range(n):
    arr.append(int(input("enter element")))
k=int(input("enter the vale of k"))
if k>n:
    k=k%n
arr=arr[-k:]+arr[:k]
print("rotated array is", arr)

'''que 8 find pair with given sum'''
def find_pair(arr, target):
    seen = set()
    for num in arr:
        if target - num in seen:
            return (target - num, num)
        seen.add(num)
    return None
print(find_pair([2,8,1,6,3, 7, 11, 15], 9))

'''que 9 remove duplicate from array while maintaing order'''
def remove_duplicates(arr):
    seen = set()
    result = []
    for num in arr:
        if num not in seen:
            result.append(num)
            seen.add(num)
    return result
'''que 10 merge two sorted array'''
def merge_sorted(arr1, arr2):
    i = j = 0
    result = []

    while i < len(arr1) and j < len(arr2):
        if arr1[i] < arr2[j]:
            result.append(arr1[i])
            i += 1
        else:
            result.append(arr2[j])
            j += 1

    result.extend(arr1[i:])
    result.extend(arr2[j:])
    return result

'''que 11 merge two sorted array'''
def merge_sorted(arr1, arr2):
    i = j = 0
    result = []

    while i < len(arr1) and j < len(arr2):
        if arr1[i] < arr2[j]:
            result.append(arr1[i])
            i += 1
        else:
            result.append(arr2[j])
            j += 1

    result.extend(arr1[i:])
    result.extend(arr2[j:])
    return result

'''que 10 one more way'''
n1=int(input("enter total no. of elements"))
arr1=[]
for i in range(n1):
    arr1.append(int(input("eneter element")))
n2=int(input("enter total no. of elements"))
arr2=[]
for i in range(n2):
    arr2.append(int(input("eneter element")))
arr3=arr1+arr2
arr3.sort()
print("merged sorted array is:", arr3)

'''que 11 remove given element'''
def remove_element(arr, val):
    return [x for x in arr if x != val]


# Taking input from user
arr = list(map(int, input("Enter array elements separated by space: ").split()))
val = int(input("Enter value to remove: "))

result = remove_element(arr, val)
print("Array after removing element:", result)

'''que 12 find missing number from 1 to n'''
def find_missing(arr, n):
    expected = n * (n + 1) // 2
    return expected - sum(arr)

'''que 13 find duplicate'''

def find_duplicates(arr):
    seen = set()
    duplicates = set()

    for num in arr:
        if num in seen:
            duplicates.add(num)
        else:
            seen.add(num)

    return list(duplicates)

arr = list(map(int, input("Enter array elements separated by space: ").split()))

result = find_duplicates(arr)

if result:
    print("Duplicate elements are:", result)
else:
    print("No duplicates found")

    
'''que 14 intersection of 2 array'''

def intersection(arr1, arr2):
    return list(set(arr1) & set(arr2))

arr1 = list(map(int, input("Enter first array elements: ").split()))
arr2 = list(map(int, input("Enter second array elements: ").split()))

result = intersection(arr1, arr2)
print("Intersection of arrays:", result)

 '''que 15 union of array'''
 
def union(arr1, arr2):
    return list(set(arr1) | set(arr2))


# Taking input
arr1 = list(map(int, input("Enter first array elements: ").split()))
arr2 = list(map(int, input("Enter second array elements: ").split()))

result = union(arr1, arr2)
print("Union of arrays:", result)


'''que 16 check if two array are equal or not'''

def arrays_equal(arr1, arr2):
    return sorted(arr1) == sorted(arr2)


# Taking input
arr1 = list(map(int, input("Enter first array elements: ").split()))
arr2 = list(map(int, input("Enter second array elements: ").split()))

if arrays_equal(arr1, arr2):
    print("Arrays are equal")
else:
    print("Arrays are not equal")

    

'''que 17 leader element'''
def leaders(arr):
    max_right = arr[-1]
    result = [max_right]

    for i in range(len(arr)-2, -1, -1):
        if arr[i] > max_right:
            max_right = arr[i]
            result.append(max_right)

    return result[::-1]
'''que 18 move zero to the end'''
def move_zeroes(arr):
    non_zero = [x for x in arr if x != 0]
    zero_count = arr.count(0)
    return non_zero + [0] * zero_count

'''que 19 subarray with give sum:positive number'''
def subarray_sum(arr, target):
    start = 0
    current_sum = 0

    for end in range(len(arr)):
        current_sum += arr[end]

        while current_sum > target:
            current_sum -= arr[start]
            start += 1

        if current_sum == target:
            return arr[start:end+1]

    return None

'''que20 rotate array left by k'''
def rotate_left(arr, k):
    n = len(arr)
    
    if n == 0:
        return arr
    
    k = k % n 
    return arr[k:] + arr[:k]

arr = list(map(int, input("Enter array elements separated by space: ").split()))
k = int(input("Enter value of k: "))

result = rotate_left(arr, k)
print("Array after left rotation:", result)

'''que 21 kth smallest element'''

def kth_smallest(arr, k):
    n = len(arr)
    
    if k <= 0 or k > n:
        return "Invalid value of k"
    
    arr.sort()
    return arr[k - 1]

arr = list(map(int, input("Enter array elements separated by space: ").split()))
k = int(input("Enter value of k: "))

print("Kth smallest element is:", kth_smallest(arr, k))


'''que 22 find all subarray'''

def all_subarrays(arr):
    n = len(arr)
    
    for i in range(n):
        for j in range(i, n):
            print(arr[i:j+1])


# Taking input
arr = list(map(int, input("Enter array elements separated by space: ").split()))

print("All subarrays are:")
all_subarrays(arr)

'''que 23 maximum sum subarray kadanes'''
def max_subarray(arr):
    max_sum = current = arr[0]

    for num in arr[1:]:
        current = max(num, current + num)
        max_sum = max(max_sum, current)

    return max_sum

'''que 24 reaaarnage alternate maxma minima'''
def rearrange_alternate(arr):
    arr.sort()
    result = []
    i, j = 0, len(arr)-1

    while i <= j:
        if i != j:
            result.append(arr[j])
            result.append(arr[i])
        else:
            result.append(arr[i])
        i += 1
        j -= 1

    return result

'''que 25 majority element'''
def majority_element(arr):
    count = 0
    candidate = None

    for num in arr:
        if count == 0:
            candidate = num
        count += (1 if num == candidate else -1)

    if arr.count(candidate) > len(arr)//2:
        return candidate
    return None
'''que 26 find peak element'''
def find_peak(arr):
    for i in range(len(arr)):
        if (i == 0 or arr[i] > arr[i-1]) and \
           (i == len(arr)-1 or arr[i] > arr[i+1]):
            return arr[i]

'''que 27 first missing positive number'''
def first_missing_positive(arr):
    s = set(arr)
    i = 1
    while True:
        if i not in s:
            return i
        i += 1

'''que 28 solve os 1s 2 s dutch national flag'''
def sort_012(arr):
    low = mid = 0
    high = len(arr) - 1

    while mid <= high:
        if arr[mid] == 0:
            arr[low], arr[mid] = arr[mid], arr[low]
            low += 1
            mid += 1
        elif arr[mid] == 1:
            mid += 1
        else:
            arr[mid], arr[high] = arr[high], arr[mid]
            high -= 1
    return arr

'''que 29 longest consecutive sequesnce'''
def longest_consecutive(arr):
    s = set(arr)
    longest = 0

    for num in s:
        if num - 1 not in s:
            length = 1
            while num + length in s:
                length += 1
            longest = max(longest, length)

    return longest

'''que 30 product of array except self no division'''
def product_except_self(arr):
    n = len(arr)
    left = [1]*n
    right = [1]*n
    result = [1]*n

    for i in range(1, n):
        left[i] = left[i-1] * arr[i-1]

    for i in range(n-2, -1, -1):
        right[i] = right[i+1] * arr[i+1]

    for i in range(n):
        result[i] = left[i] * right[i]

    return result

'''que 31 equilibrium index'''

def equilibrium_index(arr):
    total_sum = sum(arr)
    left_sum = 0

    for i in range(len(arr)):
        total_sum -= arr[i]  
        
        if left_sum == total_sum:
            return i
        
        left_sum += arr[i]

    return -1
arr = list(map(int, input("Enter array elements separated by space: ").split()))

result = equilibrium_index(arr)

if result != -1:
    print("Equilibrium index is:", result)
else:
    print("No equilibrium index found")

'''que 32 maximum product pair'''

def max_product_pair(arr):
    n = len(arr)
    if n < 2:
        return "Array must contain at least two elements"
    arr.sort()
    product1 = arr[0] * arr[1]
    
    product2 = arr[n-1] * arr[n-2]
    
    return max(product1, product2)
arr = list(map(int, input("Enter array elements separated by space: ").split()))

result = max_product_pair(arr)
print("Maximum product of any two elements is:", result)

'''que 33 maximum difference '''

def max_difference(arr):
    if len(arr)<2:
        return "Array must contain at least two elements"
    
    min_value = arr[0]
    max_diff = arr[1] - arr[0]

    for i in range(1, len(arr)):
        current_diff = arr[i] - min_value
        max_diff = max(max_diff, current_diff)
        min_value = min(min_value, arr[i])

    return max_diff
arr = list(map(int, input("Enter array elements separated by space: ").split()))

print("Maximum difference (j > i) is:", max_difference(arr))





































































































































