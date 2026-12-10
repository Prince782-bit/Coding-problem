"""
1. Write a program to find the largest element in a list.
Use a loop to compare each element and keep track of the largest value.
"""
number = [10, 25, 7, 45, 18]
largest = number[0]
for num in number:
    if num > largest:
        largest = num
print("Largest:", largest)



""" 
2. Write a program to find the smallest element in a list.
Compare every element and maintain the smallest value.
"""
number = [10, 25, 7, 45, 18]
smallest = number[0]
for num in number:
    if num < smallest:
        smallest = num
print("Smallest:", smallest)




"""
3. write a program to reverse a list without using reverse().
Use slicing[::-1] to reverse the list.
"""
numbers = [10,20,30,40,50]
reversed_list = numbers[::-1]
print(reversed_list)




"""
4. Write a program to find the second largest elements in a list.
Find the largest and second largest value while traversing the list.
"""
numbers = [10,25,7,45,18]
largest = float('-inf')
second_largest = float('-inf')
for num in numbers:
    if num > largest:
        second_largest = largest
        largest = num
    elif num > second_largest and num != largest:
        second_largest = num
print("second largest: ", second_largest)





"""
5. write a program to check whether a string is a palindrome.
A aplindrome reads the same forward and backward.
"""
text = "madam"
if text == text[::-1]:
    print("Palindrome")
else:
    print("Not palindrome")





"""
6. write a program to count the frequency of each element in a list.
Use a dictionary to store each element and its count.
"""
numbers = [1,2,2,3,1,2,4]
frequency = {}
for num in numbers:
    if num in frequency:
        frequency[num] += 1
    else:
        frequency[num] = 1
print(frequency)



"""
7. write a program to remove duplicate elements from a list.
Use a set or manually check whether an element already exists.
"""
numbers = [1,2,2,3,4,4,5]
result = []
for num in numbers:
    if num not in result:
        result.append(num)
print(result)



"""
8. write a program to find the sum of all elements in a list.
Initialize total = 0 and add each element to it.
"""
numbers = [10,20,30,40]
total = 0
for num in numbers:
    total += num
print("Sum:",total)



"""
9. write a program to search for an element in a list using linear search.
Linear search checks each element one by one until the required element is found.
"""
number = [10,20,30,40,50]
target = 30
found = False
for num in number:
    if num == target:
        found = True
        break
if found:
    print("Element Found")
else:
    print("Element Not Found")




"""
10. write a program to check whether a list is sorted in ascending order.
compare every element with the next element, if any element is greater than the next element, the list is not sorted.
"""
number = [10,20,30,40,50]
sorted_list = True
for i in range(len(number) - 1):
    if number[i] > number[i + 1]:
        sorted_list = False
if sorted_list:
    print("List is sorted")
else:
    print("List is not sorted")





""" 
11. Write a program to search for an element in an array using Linear Search.
* DS: array/list
* A: linear search
Linear search main hum array ke elements ko one by one check karte hai.
"""
arr = [10,20,30,40,50]
target = 40
for i in range(len(arr)):
    if arr[i] == target:
        print("element found at index:", i)
        break
else:
    print("Element not found")
" TM C: Best case: O(1), worst case: O(n), average case: O(n) "
" Space Complexity: O(1) "



"""
12. write a program to search for an element using binary search.
* DS: Array/list
* A: Binary search
* Technique: Divide and conquer
Binary search sirf sorted array par directly apply hota hai.
"""
arr = [10,20,30,40,50,60,70]
target = 60
low = 0
high = len(arr) - 1

while low <= high:
    mid = (low + high) // 2
    if arr[mid] == target:
        print("Element found at index: ", mid)
        break
    elif arr[mid] < target:
        low = mid + 1
    else:
        high = mid - 1
else:
    print("Element not found")
" TM c: best case: O(1) "
" worst case: O(log n) "
" S C: O(1) "




"""
13. write a program to reverse an array using the two pointer technique.
* DS: Array/list
* A: Two pointers
Two pointer technique mein hum 2 indexes use karte hain.
"""
arr = [10,20,30,40,50]
left = 0
right = len(arr) - 1
while left < right:
    arr[left], arr[right] = arr[right], arr[left]
    left += 1
    right -= 1
print("Reversed array:", arr)
" Time complexity: O(n) "
"  Space complexity: O(1) "




"""
14. write a program to find duplicate elements in an array.
* DS: array + hash set
* A: Hashing
set ka use karke hum check karte hai ki element pehle aa chuka hai ya nhi.
"""
arr = [10,20,30,30,40,10,50]
seen = set()
duplicates = set()
for num in arr:
    if num in seen:
        duplicates.add(num)
    else:
        seen.add(num)
print("Duplicates: ", duplicates)
" Time complexity: O(n) "
" Space complexity: O(n) "




"""
15. write a program to find the first non-repeating element in an array.
* DS: array + hash map
* T: Frequency counting/ hashing
pahle har element ki frequency count krege, phir array ko dobara traverse karke pehle element jiska count 1 hai usse return karege.
"""
arr = [4,5,1,2,1,4,5]
frequency = {}
for num in arr:
    frequency[num] = frequency.get(num, 0) + 1

for num in arr:
    if frequency[num] == 1:
        print("First non-repeating element: ", num)
        break
else:
    print("No non-repeating element")
" TM C: O(n) "
" S C: O(n) "





"""
16. Write a program to move all zero to the end of an array.
* DS: array/list
* T: Two pointers
EK pointer pos non-zero elements ki correct position maintain karege.
"""
arr = [0,1,0,3,12]
pos = 0
for i in range(len(arr)):
    if arr[i] != 0:
        arr[pos], arr[i] = arr[i], arr[pos]
        pos += 1
print("Array:", arr)
" TM C: O(n) "
" S C: O(1) "




"""   
17. An array contains number from 1 to n, but one number is missing. find the missing number.
* DS: Array
* A: mathematical approach
1 se n tak expected sum
"""
arr = [1,2,3,5,6]
n = 6
expected_sum = n * (n + 1) // 2
actual_sum = sum(arr)
missing = expected_sum - actual_sum
print("Missing number:", missing)
" TM C: O(n) "
" S C: O(1) "





"""
18. Write a program to check whether parentheses are balanced.
* DS: stack
* T: LIFO
opening brackets ko stack main push karege. closing brackets aane par stack ke top se matching opening bracket remove karege.
"""
text = "({[]})"
stack = []
pairs = {
    ')':'(',
    '}':'{',
    ']':'['
}
balanced = True

for char in text:
    if char in "({[":
        stack.append(char)
    elif char in ")}]":
        if not stack or stack.pop() != pairs[char]:
            balanced = False
            break
if balanced and not stack:
    print("Balanced")
else:
    print("not balanced") 
"  TM C: O(n) "
" S C: O(n)  "




"""
19. write a program to implement a stack using a list.
* DS: stack
* Principle: LIFO
push: element add, pop: last element remove, peak: top element seek.
"""
stack = []
# push
stack.append(10)
stack.append(20)
stack.append(30)
print("Stack:",stack)

# pop
removed = stack.pop()
print("Removed:", removed)
print("Stack after pop: ", stack)

# peak
print("Top:", stack[-1])
" S c: O(n) "




"""
20. Write a program to implement a Queue.
* DS: Queue
* P: FIFO
Queue mai jo element pehle enter karta hai, woh pehle exit karta hai.
"""
from collections import deque
queue = deque()
# Enqueue
queue.append(10)
queue.append(20)
queue.append(30)
print("Queue: ",queue)

# Dequeue
removed = queue.popleft()
print("Removed:",removed)
print("Queue after dequeue:", queue)
# front
print("Front: ", queue[0])
" TM C: Enqueue - O(1), Dequeue - O(1), Front - O(1) "
" S C: O(n)  "





"""
21. write a program to sort an array using Bubble sort.
* DS: Array
* A: Bubble sort
* Technique: Comparison based sorting
Bubble sort mein adjacent elements ko compare karke swap karte hai.
"""
arr = [5,3,4,1,2]
n = len(arr)
for i in range(n):
    for j in range(0, n - i - 1):
        if arr[j] > arr[j + 1]:
            arr[j], arr[j + 1] = arr[j + 1], arr[j]
print("Sorted Array: ", arr)
" T C: Best: O(n) with optimization, average: O(n^2), Worst: O(n^2) "
"   S C: O(1) "




"""
22. write a program to sort an array using selection sort.
* DS: Array, Selection sort.
Har position ke liye remaining array mein smallest element find karke us position par rakhte hein.
"""
arr = [64, 25, 12, 22, 11]
n = len(arr)

for i in range(n):
    min_index = i
    for j in range(i + 1, n):
        if arr[j] < arr[min_index]:
            min_index = j
    arr[i], arr[min_index] = arr[min_index], arr[i] 
print("Sorted array: ",arr)
" T C:  O(n^2) "
"   S C: O(1) "



"""
23. Write a program to sort an array using insertion sort.
* DS: array, insertion sort
insertion sort mein ak element uthakar usse already sorted portion mein correct position par insert karte hai.
"""
arr = [5,2,4,6,1,3]
for i in range(1, len(arr)):
    key = arr[i]
    j = i - 1

    while j >= 0 and arr[j] > key:
        arr[j + 1] = arr[j]
        j -= 1
    arr[j + 1] = key
print("Sorted array: ", arr)
" T C: Best: O(n), Worst: O(n^2) "
"   S C: O(1) "



"""
24. write a program to find the two numbers whose sum is equal to a given target.
* DS: array, hashing, hash set
har number ke liye check karenge.
"""
arr = [2,7,11,15]
target = 9
seen = set()

for num in arr:
    required = target - num
    if required in seen:
        print("Pair:", required, num)
        break
    seen.add(num)
" T C: O(n) "
" S C: O(n)"





"""
25. write a program to remove duplicates from a sorted array using the Two Pointer Technique.
* DS: array, two pointers
sorted array mein duplicate elements adjacent hote hai.
"""
arr = [1,1,2,2,3,4,4]
i = 0
for j in range(1, len(arr)):
    if arr[j] != arr[i]:
        i += 1
        arr[i] = arr[j]
result = arr[:i + 1]
print("Array: ", result)
" T C: O(n) "
" S C: O(1)"





"""
26. write a program to check whether two strings are anagrams.
* DS: Hashing, hash map/ dictionary
dono strings ke characters ki frequency compare karenge.
"""
str1 = "listen"
str2 = "silent"
frequency = {}
for char in str1:
    frequency[char] = frequency.get(char, 0) + 1

for char in str2:
    if char not in frequency:
        print("Not Anagram")
        break
    frequency[char] -= 1
else:
    if all(value == 0 for value in frequency.values()):
        print("Anagram")
    else:
        print("Not Anagram")
" T C: O(n) "
" S C: O(k)"




"""
27. write a program to find the common elements between two array.
* DS: array, hash set.
pehle first array ke element ko set mein store karenge. phir second array ke elements check karenge.
"""
arr1 = [1,2,3,4,5]
arr2 = [3,4,5,6,7]
set1 = set(arr1)
result = []

for num in arr2:
    if num in set1:
        result.append(num)
print("Intersection: ", result)
" T C: O(n + m) "
" S C: O(n)"




"""
28. write a program to find the maximum sum of a contiquous subarray.
* DS: array, kadane's Algorithm
har position par calculate karte hain ki:
current subarray continue karna better hai ya current element se new subarray start karna?
"""
arr = [-2, 1, -3, 4, -1, 2, 1, -5, 4]
current_sum = arr[0]
max_sum = arr[0]
for i in range(1, len(arr)):
    current_sum = max(arr[i], current_sum + arr[i])
    max_sum = max(max_sum, current_sum)
print("Maximum Subarray sum: ", max_sum)
" T C: O(n) "
" S C: O(1)"





"""
29. Write a program to move all negative numbers to the left side of a array.
* DS: array, two pointers/partition technique 
EK pointer maintain karenge jahan next negative number place karna hai.
"""
arr = [1, -2, 3, -4, 5, -6]
pos = 0
for i in range(len(arr)):
    if arr[i] < 0:
        arr[pos], arr[i] = arr[i], arr[pos]
        pos += 1
print("Array: ",arr)
" T C: O(n) "
" S C: O(1)"




"""
30. write a program to find the element that appears more than n/2 times.
* DS: array, boyer-moore voting algorithm.
ek condidate aur count maintain karte hain.
"""
arr = [2,2,1,1,1,2,2]
candidate = None
count = 0
for num in arr:
    if count == 0:
        candidate = num

    if num == candidate:
        count += 1
    else:
        count -= 1
print("Majority Element: ", candidate)
" T C: O(n) "
" S C: O(1)"





"""
31. write a program to reverse a string using a stack.
* DS: Stack
* Principle: LIFO
string ke characters ko stack mein push krenge . phir pop karne par characters reverse order mein milege.
"""
text = "hello"
stack = []
for char in text:
    stack.append(char)
result = ""
while stack:
    result += stack.pop()
print("Reversed:", result)
" T C: O(n) "
" S C: O(n) "



"""
32. write a program to check whether brackets are balanced using stack.
* DS: Stack
* A: stack-based matching
opening brackets ko stack mein push karenge. closing bracket aane par matching opening bracket ko pop krerenge
"""
text = "{[()]}"
stack = []
pairs = {
    ')':'(',
    ']':'[',
    '}':'{'
}
for char in text:
    if char in "([{":
        stack.append(char)
    elif char in "}])":
        if not stack or stack.pop()  != pairs[char]:
            print("Not Balanced")
            break
else:
    if not stack:
        print("Balanced")
    else:
        print("Not Balanced")
" T C: O(n) "
" S C: O(n) "

 


"""
33. write a program to implement a Queue uing a python list.
* DS: Queue
* Principle: FIFO
Queue mein: FIFO
"""
queue = []
# Enqueue 
queue.append(10)
queue.append(20)
queue.append(30)
print("Queue:", queue)

# Dequeue
removed = queue.pop(0)
print("Removed:", removed)
print("Queue:", queue)
" T C: Enquque: O(1), Dequeue using pop(o): O(n) "




"""
34. Write a program to find the middle element of a linked list.
* DS: singly linked list
* Technique: Slow and fast pointers
Do pointers use karenge: slow: 1 step move, fast: 2 step move.
jab fast end par pahuchta hai, slow middle par hota hai.
"""
class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

head = Node(10)
head.next = Node(20)
head.next.next = Node(30)
head.next.next.next = Node(40)
head.next.next.next.next = Node(50)

slow = head
fast = head

while fast and fast.next:
    slow = slow.next
    fast = fast.next.next
print("Middle: ", slow.data)
" T C: O(n) "
" S C: O(1) "




"""
35. write a program to reverse a singly linked list.
* DS: Linked list
* Technique: Three Pointers
Hum 3 pointers use krenge: previous, current, next.
"""
class Node:
    def __init__(self, data):
        self.data = data
        self.next = None
head = Node(10)
head.next = Node(20)
head.next.next = Node(30)

previous = None
current = head

while current:
    next_node = current.next
    current.next = previous
    previous = current
    current = next_node
head = previous
while head:
    print(head.data, end=" ")
    head = head.next
" T C: O(n) "
" S C: O(1) "



"""
36. write a program to search for an element in a linked list.
* DS: linked list
* A: linear search
"""
class Node:
    def __init__(self, data):
        self.data = data
        self.next = None
head = Node(10)
head.next = Node(20)
head.next.next = Node(30)
head.next.next.next = Node(40)

target = 30
current = head

while current:
    if current.data == target:
        print("Element Found")
        break
    current = current.next
else:
    print("Element not Found")



"""
37. write a program to count the number of nodes in a linked list.
* DS: linked list
* T: Traversal
"""
class Node:
    def __init__(self, data):
        self.data = data
        self.next = None
head = Node(10)
head.next = Node(20)
head.next.next = Node(30)
head.next.next.next = Node(40)

count = 0
current = head

while current:
    count += 1
    current = current.next
print("Number of nodes: ", count)
" T C: O(n) "
" S C: O(1) "



"""
38. Write a program to insert a new node at the beginning of a linked list.
* DS: linked list
* Operation: insertion
New node ka next current head ko point karega, phir new node ko head bana denge.
"""
class Node:
    def __init__(self, data):
        self.data = data
        self.next = None
head = Node(20)
head.next = Node(30)

new_node = Node(10)
new_node.next = head
head = new_node
current = head

current = head
while current:
    print(current.data, end=" ")
    current = current.next
" T C: O(1) "
" S C: O(1) "



"""
39. write a program to delete a node from a linked list.
* DS: linked list
* operation: Deletion
agar 20 delete karna hai
"""
class Node:
    def __init__(self, data):
        self.data = data
        self.next = None
head = Node(10)     
head.next = Node(20)
head.next.next = Node(30)
target = 20
current = head

while current and current.next:
    if current.next.data == target:
        current.next = current.next.next
        break
    current = current.next
current = head

while current:
    print(current.data, end=" ")
    current = current.next
" T C: O(n) "
" S C: O(1) "




"""
40. write a program to detect whether a linked list contains a cycle.
* DS: linked list
* A: floyd's cycle detection algorithm, T: slow and fast pointers
Do pointers: slow = 1step, fast = 2step
agar cycle hai, dono pointers eventually ek doosre se milege.
"""
class Node:
    def __init__(self, data):
        self.data = data
        self.next = None
head = Node(10)  
second = Node(20)
third = Node(30)
fourth = Node(40)

head.next = second
second.next = third
third.next = fourth

# creating cycle
fourth.next = second

slow = head
fast = head
cycle_found = False

while fast and fast.next:
    slow = slow.next
    fast = fast.next.next

    if slow == fast:
        cycle_found = True
        break

if cycle_found:
    print("Cycle Found")
else:
    print("No Cycle")
" T C: O(n) "
" S C: O(1) "




"""
41. write a program to find the length of a linked list using recursion.
* DS: limked list
* A: Recursion
har recursive call ek node ko count kregi
"""
class Node:
    def __init__(self, data):
        self.data = data
        self.next = None
head = Node(10)
head.next = Node(20)
head.next.next = Node(30)
def length(node):
    if node is None:
        return 0
    return 1 + length(node.next)
print("length:", length(head))
" T C: O(n) "
" S C: O(n) because of the recursion call stack."




"""
42. write a program to find factorial of a number using recursion.
* DS: A:recusion
Factorial: 5x4x3x2x1
Recusive relation: n! = n*(n-1)!
"""
def factorial(n):
    if n == 0 or n == 1:
        return 1
    return n * factorial(n - 1)
print("Factorial:", factorial(5))
" T C: O(n) "
" S C: O(n) "





"""
43. write a program to generate fibonacci numbers using recursion.
* DS: A: recursion
* concept: fibonacci sequence
fibonacci: 0,1,1,2,3,5,8..
f(n) = f(n - 1) + f(n - 2)
"""
def fibonacci(n):
    if n <= 1:
        return n
    return fibonacci(n - 1) + fibonacci(n - 2)

for i in range(7):
    print(fibonacci(i), end=" ")
" T C: O(2^n) "
" S C: O(n) "




"""
44. write a program to create a binary tree.
* DS: binary tree
Binary Tree mein har node ke maximum 2 children ho sakte hain.
* left child, right child
"""
class Node:
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None

root = Node(10)
root.left = Node(20)
root.right = Node(30)

print("Root:", root.data)
print("Left:", root.left.data)
print("Right:", root.right.data)




"""
45. write a program to perform inorder traversal of binary tree.
* DS: binary tree, A: tree traversal, T: inorder.
Inorder ka order left- root- right
"""
class Node:
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None
root = Node(10)
root.left = Node(20)
root.right = Node(30)

def inorder(node):
    if node is not None:
        inorder(node.left)
        print(node.data, end=" ")
        inorder(node.right)
inorder(root)
print()


"""
46. write a program to perform preoder traversal.
* DS: Binary Tree
* A: Tree traversal
preorder: root-> left -> right
"""
class Node:
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None

root = Node(10)
root.left = Node(20)
root.right = Node(30)
def preorder(node):
    if node is not None:
        print(node.data, end=" ")
        preorder(node.left)
        preorder(node.right)
preorder(root)
print()



"""
47. write a program to perform postorder traversal.
* DS: Binary Tree
* A: tree traversal
postorder: left - right - root
"""
class Node:
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None

root = Node(10)
root.left = Node(20)
root.right = Node(30)
def postorder(node):
    if node is not None:
        postorder(node.left)
        postorder(node.right)
        print(node.data, end=" ")
postorder(root)




"""
48. write a program to find the maximum element in a binary tree.
* DS: Binary tree
* A: tree traversal + recursion
left aur right subtree mein maximum value find karke root se compare krenge.
"""
class Node:
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None

root = Node(10)
root.left = Node(25)
root.right = Node(15)
root.left.left = Node(5)
root.left.right = Node(30)

def find_max(node):
    if node is None:
        return float("-inf")
    left_max = find_max(node.left)
    right_max = find_max(node.right)
    return max(node.data, left_max, right_max)
print("Maximum:", find_max(root))
" T C: O(n) "
" S C: O(n) "




"""
49. write a program to search for an element in a binary search tree.
* DS: Binary search tree, A: binary search
"""
class Node:
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None

root = Node(50)
root.left = Node(30)
root.right = Node(70)
root.left.left = Node(20)
root.left.right = Node(40)
def search(root, target):
    if root is None:
        return False
    
    if root.data == target:
        return True
    
    if target < root.data:
        return search(root.left, target)
    return search(root.right, target)

target = 40
if search(root, target):
    print("Element Found")
else:
    print("Element Not Found")
" T C: average: O(log n), word: O(n) "
" S C: O(h) "



"""
50. write a program to find the height of a Binary Tree.
* DS: Binary Tree, A: Recursion.
Tree ki height = longest path from root to leaf.
"""
class Node:
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None

root = Node(10)
root.left = Node(20)
root.right = Node(30)
root.left.left = Node(40)

def height(node):
    if node is None:
        return 0
    left_height = height(node.left)
    right_height = height(node.right)

    return 1 + max(left_height, right_height)
print("Height:", height(root))
" T C: O(n) "
" S C: O(h) "




"""
51. write a program to find the Kth largest element in an array.
* DS: array, heap, min heap.
heap ka use karke hum efficiently Kth largest element find kar sakte hain.
python mein heapq min heap provide karta hai.
"""
import heapq
arr = [3,2,1,5,6,4,8]
k = 2
heap = []
for num in arr:
    heapq.heappush(heap, num)

    if len(heap) > k:
        heapq.heappop(heap)
print("Kth Largest:", heap[0])
" T C: O(n log k) "
" S C: O(k) "





"""
52. write a program to find the Kth smallest element in an array.
* DS: array, heap, max heap concept.
Kth smallest find tkarne ke liye K elements ka heap maintain kar sakte hain.
"""
import heapq
arr = [7,10,4,3,20,15]
k = 3
heap = []
for num in arr:
    heapq.heappush(heap, -num)

    if len(heap) > k:
        heapq.heappop(heap)
print("Kth Smallest:", -heap[0])
" T C: O(n log k) "
" S C: O(k) "





"""
53. write  a program to merge two sorted arrays into one sorted array.
* DS: arrays, Two pointers.
Dono arrays ke beginning par pointers rakhenge aur smaller element ko result mein add karenge
"""
arr1 = [1,3,5]
arr2 = [2,4,6]
i = 0
j = 0
result = []

while i < len(arr1) and j < len(arr2):
    if arr1[i] < arr2[i]:
        result.append(arr1[i])
        i += 1
    else:
        result.append(arr2[j])
        j += 1

while i < len(arr1):
    result.append(arr1[i])
    i += 1

while j < len(arr2):
    result.append(arr2[j])
    j += 1
print("Merged Array:", result)
" T C: O(n + m) "
" S C: O(n + m) "





"""
54. write a program to create a min heap.
* DS: heap, priority queue concept.
min heap mein smallest element root/top par hota hai.
"""
import heapq
heap = []
heapq.heappush(heap, 30)
heapq.heappush(heap, 10)
heapq.heappush(heap, 20)
heapq.heappush(heap, 5)
print("Min Heap:", heap)
print("Minimum:", heapq.heappop(heap))
" TC: insert: O(lon n), remove minimum: O(log n), peek minimum: O(1)"





"""
55. write a program to implement a max heap using python.
* DS: Heap, priority queue
max heap mein largest element top par hota hai.
python mein direct max heap nhi hai, isliye negative values use karte hain.
"""
import heapq
heap = []
heapq.heappush(heap, -30)
heapq.heappush(heap, -10)
heapq.heappush(heap, -20)
heapq.heappush(heap, -50)
maximum = -heapq.heappop(heap)
print("Maximum:", maximum)



"""
56. write a program to represent a graph using an adjacency list.
* DS: Graph, adjacency list.
graph mein vertices/nodes aur edges hote hain.
"""
graph = {
    "A": ["B", "C"],
    "B": ["A", "D"],
    "C": ["A", "D"],
    "D": ["B", "C"]
}
print(graph)
" SC: O(v + e) "






"""
57. write a program to perform Breadth First Search (BFS) on a graph.
* DS: graph, BFS, Queue
BFS graph ko level by traverse karta hai, bfs mein queue use hoti hai.
"""
from collections import deque
graph = {
    "A": ["B", "C"],
    "B": ["D", "E"],
    "C": ["F"],
    "D": [],
    "E": [],
    "F": []
}
queue = deque(["A"])
visited = set()

while queue:
    node = queue.popleft()
    if node not in visited:
        print(node, end=" ")
        visited.add(node)

        for neighbor in graph[node]:
            queue.append(neighbor)
" T C: O(V + E) "
" S P : O(V) "





"""
58. write a program to perform Depth First search (dfs).
* DS: graph, DFS, stack/recursion.
DFS ek path ko deeply explore karta hai before moving to another path.

"""
graph = {
    "A": ["B", "C"],
    "B": ["D", "E"],
    "C": ["F"],
    "D": [],
    "E": [],
    "F": []
}
visited = set()
def dfs(node):
    if node in visited:
        return 
    print(node, end=" ")
    visited.add(node)
    for neighbor in graph[node]:
        dfs(neighbor)
dfs("A")
" TC:  O(V + E) "
" SP: O(V) "





"""
59. Write a program to detect a cycle in a undirected graph.
* DS: graph, DFS, cycle detection.
DFS ke through graph traverse karte waqt agar koe already visited node milti hai jo current node ka parent nhi hai, to cycle exist karti hai.
"""
graph = {
    0: [1,2],
    1: [0,2],
    2: [0, 1]
}
visited = set()

def has_cycle(node, parent):
    visited.add(node)
    for neighbor in graph[node]:
        if neighbor not in visited:
            if has_cycle(neighbor, node):
                return True
        elif neighbor != parent:
            return True
    return False
if has_cycle(0, -1):
    print("Cycle Found")
else:
    print("No Cycle")
"  T C: O(V + E) "
" S C : O(V) "





"""
60. Write a program to find the shortest path between two nodes in an unweighted graph using BFS.
* DS: Graph, BFS, Queue, Shortest path.
Unweighted graph mein BFS shortest path find karne ke liye useful hai.
"""
graph = {
    "A": ["B", "C"],
    "B": ["D"],
    "C": ["D"],
    "D": ["E"],
    "E": []
}
start = "A"
target = "E"

queue = deque([(start, [start])])
visited = set()

while queue:
    node, path = queue.popleft()
    if node == target:
        print("Shorted path: ", path)
        break
    if node in visited:
        continue
    visited.add(node)
    for neighbor in graph[node]:
        if neighbor not in visited:
            queue.append((neighbor, path + [neighbor]))
"  TC: O(V + E) "
" SC : O(V) "





"""
61. write a program to find the maximum sum of K consecutive elements.
* DS: array, sliding window.
agar k = 3 hai, to har baar 3 elements ka window  consider karenge.
instead of baar-baar sum calculate karne ke, window ko slide karenge.
"""
arr = [2,1,5,1,3,2]
k = 3
window_sum = sum(arr[:k])
max_sum = window_sum
for i in range(k , len(arr)):
    window_sum += arr[i]
    window_sum -= arr[i - k]

    max_sum = max(max_sum, window_sum)
print("Maximum sum: ", max_sum)
"  T C: O(n) "
" S p: O(1) "




"""
62. write a program to find the length of the longest substring without repeating characters.
* DS: string, sliding window, hash set.
"""
text = "abcabcbb"
left = 0
seen = set()
max_length = 0
for right in range(len(text)):
    while text[right] in seen:
        seen.remove(text[left])
        left += 1
    seen.add(text[right])
    max_length = max(max_length, right - left + 1)
print("Longest Length:", max_length)
"  T C: O(n) "
" S p: O(n) "




"""
63. write a program to check whether a string is a palindrome using twi pointers.
* DS: string, two pointers
palindrome forward aur backward same hota hai. 
"""
text = "madam"
left = 0
right = len(text) - 1
is_palindrome = True

while left < right:
    if text[left] != text[right]:
        is_palindrome = False
        break
    left += 1
    right -= 1
if is_palindrome:
    print("Palindrome")
else:
    print("Not palindrome")
"  T C: O(n) "
" S p: O(1) "





"""
64. write a program to reverse an array using recursion.
* DS: array, recursion, two pointers
first aur last element swap krenge, phir pointers ko ander move krenge.
"""
arr = [1,2,3,4,5]
def reverse(left, right):
    if left >= right:
        return 
    arr[left], arr[right] = arr[right], arr[left]
    reverse(left + 1, right - 1)
reverse(0, len(arr) - 1)
print("Reversed array:", arr)
"  T C: O(n) "
" S p: O(1) due to recursion stack."




"""
65. write a program to generate all permutations of a string.
* Ds: recursion, backtracking.
permutation means characters ko different orders mein arrange karna.
"""
def permutations(text, current = " "):
    if len(text) == 0:
        print(current)
        return 
    for i in range(len(text)):
        remaining = text[:i] + text[i + 1:]
        permutations(remaining, current + text[i])
permutations("ABC")
"  T C: O(n x n!) "
" S p: O(n) recursion depth, excluding output storage." 




"""
66.  write a program to generate all subsets of an array.
* DS: recursion, backtracking, array.
har element  ke liye 2 choice hain. 
"""
arr = [1,2]
result = []
def subsets(index, current):
    if index == len(arr):
        result.append(current.copy())
        return
    # Include
    current.append(arr[index])
    subsets(index + 1, current)
    current.pop()

    # Exclude
    subsets(index + 1, current)
subsets(0,[])
print("Subsets:", result)
"  T C: O(n x 2^n) "
" S p: O(n) recursion stack, excluding output "





"""
67. write a program to find the first repeating character in a string.
* DS: string, hash set
characters ko set mein store karenge.
agar char already set mein hai woh first repeating char hai.
"""
text = "abcdbea"
seen = set()
for char in text:
    if char in seen:
        print("First Repeating Charcter:", char)
        break
    seen.add(char)
"  T C: O(n) "
" S p: O(n) "






"""
68. write a program to find the length of the longest consecutive sequence.
* DS: array, hash set.
"""
arr = [100, 4, 200, 1, 3, 2]
numbers = set(arr)
longest = 0

for num in numbers:
    if num - 1 not in numbers:
        current = num
        length = 1
        while current + 1 in numbers:
            current += 1
            length += 1
        longest = max(longest, length)
print("Longest Consecutive length:", longest)
"  T C: average: O(n) "
" S p: O(n) "





"""
69. write a program to count the frequency of each element in an array.
* DS: array, hash map/ dictionary
Dictionary mein: 
"""
arr = [1,2,2,3,1,1,4]
frequency = {}
for num in arr:
    frequency[num] = frequency.get(num, 0) + 1
print("Frequency:",frequency)
"  T C: O(n) "
" S p: O(n) "




"""
70. you are given stock price for different days. find the maximum profit possible by buying once and selling once.
* DS: array, greedy approach
[7,1,5,3,6,4]
"""
prices = [7,1,5,3,6,4]
min_price = prices[0]
max_profit = 0

for price in prices:
    min_price = min(min_price, price)
    profit = price - min_price
    max_profit = max(max_profit, profit)
print("Maximum profit:", max_profit)
"  T C: O(n) "
" S p: O(1) "




"""
71. write a program to find whether an array contains a pairs whose difference is equal to k.
* DS: array, hash set, hashing.
har number num ke liye check krenge.
"""
arr = [1,5,3,4,2]
k = 2
seen = set()

for num in arr:
    if num + k in seen or num - k in seen:
        print("Pair found")
        break
    seen.add(num)
else:
    print("Pair Not Found")
"  T C: O(n) "
" S p: O(n) "





"""
72. write a program to search for an element using binary search.
* DS: array, searching, binary search, divide and conquer.
binary search sorted array par kaam karta hai. har step mein search space ko half kar dete hain. 
"""
arr = [10,20,30,40,50,60,70]
target = 50
left = 0
right = len(arr) - 1

while left <= right:
    mid = (left + right) // 2
    if arr[mid] == target:
        print("Element Found at index:", mid)
        break
    elif target < arr[mid]:
        right = mid - 1
    else:
        left = mid + 1
else:
    print("Element not found")
"  T C: O(log n) "
" S p: O(1) "




"""
73. write a program to find the duplicate number in an array.
* DS: array, hsah set, hashing
har element ko set mein store karenge.
"""
arr = [1,3,4,2,2]
seen = set()
for num in arr:
    if num in seen:
        print("Duplicate Numbers: ", num)
        break
    seen.add(num)
"  T C: O(n) "
" S p: O(n) "





"""
74. write a program to check whether two strings are anagrams using sorting.
* DS: string, sorting
agar do strings ke char same hai to sort karne ke baad dono strings same ho jaygi.
"""
str1 = "listen"
str2 = "silent"
if sorted(str1) == sorted(str2):
    print("Anagram")
else:
    print("Not Anagram")
"  T C: O(n log n) "
" S p: O(n) "




"""
75. write a program to find the second largest element in an array without sorting.
* DS: array, one-pass traversal
do variables maintain karenge: har variable ko compare karke update karenge
"""
arr = [10,5,20,8,15]
largest = float("-inf")
second_largest = float("-inf")
for num in arr:
    if num > largest:
        second_largest = largest
        largest = num
    elif num > second_largest and num != largest:
        second_largest = num
print("Second Largest:", second_largest)
"  T C: O(n) "
" S p: O(1) "