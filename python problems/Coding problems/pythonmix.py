# # 1. Write a program to swap two numbers without using a third variable.
# """
# swaping means exchanging the values of two variables. python allows swapping in a single line using tuple unpacking.

# a = 10
# b = 20
# a, b = b, a
# print("a =", a)
# print("b =", b)  




# # 2. Write a program to check whether a number is even or odd.
# An even number is divisible by 2, while an odd number is not.

# num = 17
# if num%2 == 0:
#     print("Even")
# else:
#     print("Odd")



# # 3. Write a program to find the largrest of three numbers.
# Use comparison operations with if-elif-else to find the greatest value.

# a = 15
# b = 45
# c = 30
# if a >= b and a >= c:
#     print(a)
# elif b >= a and b >= c:
#     print(b)
# else:
#     print(c)



# # 4. Write a program to reverse a string.
# python slicing can reverse a string using[::-1]
# text = "Python"
# print(text[::-1])

# without using [::-1]
# def reverse_string(text):
#     reversed_text = ""
#     for ch in text:
#         reversed_text = ch + reversed_text
#     return reversed_text
# text = "Python is a programming language"
# print(reverse_string(text))


# # 5. Write a program to count the number of vowels in a string.
# Traverse each character and count vowels.

# text = "Interview"
# count = 0
# for ch in text.lower():
#     if ch in "aeuio":
#         count += 1
# print(count)



# # 6. Write a program to calculate the factorial of a number.
# Factorial of n is the product of all numbers from 1 to n.

# num = 5
# fact = 1
# for i in range(1, num + 1):
#     fact *= i
# print(fact)




# # 7. Write a program to check whether a string is a palindrome.
# A palindrome reads the same forword and backword

# text = "madam"
# if text == text[::-1]:
#     print("Palindrome")
# else:
#     print("Not palin")



# # 8. Write a program to find the sum of all elements in a list.
# Use the built-in sum() function.
# numbers = [10,20,30,40]
# print(sum(numbers))

# without using sum()
# def total_sum(numbers):
#     total =0 
#     for num in numbers:
#         total = total + num
#     return total
# numbers = [10,20,30,40]
# print(total_sum(numbers))



# # 9. Write a program to print the multiplication table of a number.
# Use a for loop from 1 to 10

# num = 5
# for i in range(1,11):
#     print("5 x", i,  "=",  num * i)


# # 10. Write a program to remove duplicates from a list.
# A set store only unique elements.
# numbers = [1,2,2,3,4,4,5]
# unique = list(set(numbers))
# print(unique)

# without using set()
# def remove_duplicates(numbers):
#     unique = []
#     for num in numbers:
#         if num not in unique:
#             unique.append(num)
#     return unique
# numbers = [1,2,2,3,4,4,5]
# print(remove_duplicates(numbers))


"""             """



# # 11. Write a program to find the second largest element in a list.
# Find the maximum element first, remove it, then find the maximum again. this gives the second largest element.
# numbers = [10,50,30,80,60]
# numbers.remove(max(numbers))
# print(max(numbers))

# without using max() or remove()
# def second_largest(number):
#     first = None
#     second = None
#     for num in number:
#         if first is None or num > first:
#             if first != num:
#                 second = first
#                 first = num
#         elif num != first and (second is None or num > second):
#             second = num
#     return second
# number = [10,50,40,80,60]
# print(second_largest(number))



# # 12. Write a program to count the frequency of each character in a string.
# Use a dictionary to store each character and its occurence count

# text = "apple"
# freq = {}
# for ch in text:
#     freq[ch] = freq.get(ch, 0) + 1
# print(freq)



# # 13. Write a program to check whether a number is prime. 
# A prime number has exactly two factors: 1 and itself.

# num = 29
# for i in range(2, num):
#     if num%i == 0:
#         print("Not Prime")
#         break
# else:
#     print("Prime")




# # 14. Write a program to print the fibonacci series.
# Each fibonacci number is the sum of the previous two numbers

# n = 7
# a, b = 0, 1
# for i in range(n):
#     print(a, end=" ")
#     a, b = b, a + b



# # 15. Write a program to find the largest element in a list.
# Use the built-in max() function
# number = [25, 40, 18, 90, 65]
# print(max(number))

# # Without using max()
# def largest(number):
#     big = number[0]
#     for num in number:
#         if num > big:
#             big = num
#     return big
# number = [25, 40, 18, 90, 65]
# print(largest(number))



# # 16. Write a program to count the number of words in a sentence.
# split the sentence into words using splite() and count them
# text = "Python is easy to learn"
# print(len(text.split()))

# without using split() or len()
# def count_words(text):
#     count = 0
#     in_word = False
#     for ch in text:
#         if ch != " ":
#             if not in_word:
#                 count += 1
#                 in_word = True
#         else:
#             in_word = False
#     return count
# text = "Python is easy to learn"
# print(count_words(text))


# # 17. Write a program to find the sum of digits of a number.
# Extract each digit using % and //.
# num = 1234
# total = 0
# while num > 0:
#     total += num % 10
#     num //= 10
# print(total)



# # 18. Write a program to check whether two strings are anagrams.
# Two strings are anagrams if their sorted characters are the same.

# str1 = "listen"
# str2 = "silent"
# if sorted(str1) == sorted(str2):
#     print("Anagram")
# else:
#     print("NOt Anagram")




# # 19. Write a program to find the smallest element in a list.
# Use the built-in min() function
# numbers = [15, 8, 30, 2, 18]
# print(min(numbers))

# without using min().
# def smallest(number):
#     small = number[0]
#     for num in number:
#         if num < small:
#             small = num
#     return small
# number = [15,9,30,2,18]
# print(smallest(number))



# # 20. Write a program to count uppercase letters and lower in a string.
# Use isupper() and islower() methods.

# text = "PyThOn"
# upper = 0
# lower = 0
# for ch in text:
#     if ch.isupper():
#         upper += 1
#     elif ch.islower():
#         lower += 1
# print("Uppercase: ", upper)
# print("Lowercase: ", lower)




"""                      """




# # 21. Write a program to find the common elements between two lists.
# convert both lists to sets and use the intersection (&) operator.

# list1 = [1,2,3,4,5]
# list2 = [3,4,5,6,7]
# common = list(set(list1) & set(list2))
# print(common)



# # 22. Write a program to remove all spaces from a string.
# Use the replace() method.

# text = "Python Interview Questions"
# result = text.replace(" ", "")
# print(result)



# 23. Write a program to check whether a number is an armstrong number.
# An armstrong number is equal to the sum of the cubes of its digits(for a 3-digit number)

# num = 153
# temp = num
# total = 0

# while temp > 0:
#     digit = temp % 10
#     total += digit ** 3
#     temp //= 10

# if total == num:
#     print("Armstrong")
# else:
#     print("Not Armstrong")
# """


# # 24. Write a program to find the length of a list without using len().
# """ count each element using a loop """
# numbers = [10,20,30,40,50]
# count = 0
# for i in numbers:
#     count += 1
# print(count)



# # 25. Write a program to print all even numbers from to 20.
# """ Use a for loop and the modulo(%) operator   """
# for i in range(1, 21):
#     if i % 2 == 0:
#         print(i, end=" ")


# # 26. Write a program to find the ASCII value of a character.
# """  Use the built-in ord() function    """
# ch = "A"
# print(ord(ch))



# # 27. Write a program to find the largest word in a sentence.
# """   split the sentence into words and use max() with the key=len argument     """
# text = "Python programming language"
# largest = max(text.split(), key=len)
# print(largest)



# # 28. Write a program to merge two dictionaries.
# """    Use the dictionary unpacking(**) operator     """
# dict1 = {"a": 1, "b": 2}
# dict2 = {"c": 3, "d": 4}
# result = {**dict1, **dict2}
# print(result)


# # 29. Write a program to sort a list in ascending order.
# """    Use the sort() method    """
# number = [40,10,30,20,50]
# number.sort()
# print(number)

 

# # 31. write a  program to sort a list in descending order.
# """   Use the sort() method with reverse=True     """
# numbers = [40, 10, 30, 20, 50]
# number.sort(reverse=True)
# print(number)


"""                        """




# # 32. Write a program to remove duplicate elements from a list without using set().
# """    Use a new list and check whether the element already exists.    """
# number = [1,2,2,3,4,4,5]
# unique = []
# for i in number:
#     if i not in unique:
#         unique.append(i)
# print(unique)




# # 33. Write a program to count the occurrence of an element in a list.
# """      Use the count() """
# number = [1,2,2,3,2,4]
# print(number.count(2))



# # 34. Write a program to find the factorial using recursion.
# """   A recursive function calls itself until a base condition is reached       """
# def factorial(n):
#     if n == 1:
#         return 1
#     return n * factorial(n - 1)
# print(factorial(5))



# # 35. Write a program to print a right triangle star pattern.
# """      Use nested for loops        """
# for i in range(1, 6):
#     print("*" * i)



# # 36. Write a program to check a string contain only digits.
# """      Use the digit()    """
# text= "12345"
# if text.isdigit():
#     print("Only Digit")
# else:
#     print("Contaons other char")


# # 37. Write a program to find the square of each number in a list using list comprehension.
# """           List comprehesion creates a new list in a single line        """
# number = [1,2,3,4,5]
# square = [i ** 2 for i in number]
# print(square)



# # 38. Write a program to find the sum of even numbers from 1 to 10.
# """        Use a loop and add only even number    """
# total = 0
# for i in range(1,11):
#     if i%2 == 0:
#         total += i
# print(total)




# # 39. Write a program to find the missing number in a sequence.
# """       Compare the expected sum with the actual sum      """
# number = [1,2,3,5]
# n = 5
# missing = n * (n + 1) // 2 - sum(number)
# print(missing)



"""                  """




# # 41. Write a program to check whether a number is a perfect number.
# """     A perfect number is equal to the sum of its proper divisors(excluding the number itself)    """
# num = 28
# total = 0
# for i in range(1, num):
#     if num % i == 0:
#         total += i
# if total == num:
#     print("Perfect number")
# else:
#     print("not perfect number")




# # 42. Write a program to find the GCD of two numbers.
# """  The GCD is the largest number that divides both numbers        """
# a = 24
# b = 36
# while b != 0:
#     a, b = b, a % b
# print(a)


# # 43. Write a program to find the LCM of two numbers.
# """    Use the formula: lcm - (a * b)// gcd    """
# import math
# a = 12
# b = 18
# lcm = (a * b)// math.gcd(a,b)
# print(lcm)



# # 44. Write a program to find the sum of all odd numbers from 1 to 20
# """ Add only odd numbers a loop """
# total = 0
# for i in range(1, 21):
#     if i % 2 != 0:
#         total += i
# print(total)



# # 45. Write a program to transpose a matrix.
# """  Rows becomes and columns becomes rows         """
# matrix = [
#     [1,2,3],
#     [4,5,6]
# ]
# transpose = []
# for i in range(len(matrix[0])):
#     row = []
#     for j in range(len(matrix)):
#         row.append(matrix[j][i])
#     transpose.append(row)
# print(transpose)




# # 46. Write a program to sort a dictionary by keys.
# """      Use the sorted() function on dictionary keys     """
# data = {"c": 3, "a": 1, "b": 2}
# for key in sorted(data):
#     print(key, data[key])



# # 47. Write a program using a lambda function to find the square of a number.
# """   a lambda function is an anonymous (one line) function    """
# square = lambda x: x * x
# print(square(6))




# # 48. Write a program to read a file.
# """    Use the open() function in read mode("r)  """
# file = open("student.txt", "r")
# print(file.read())
# file.close()



# # 49. Write a program to handle division by zero using exception handling.
# """      Use try-except to handle runtime error         """
# try:
#     print(10/0)
# except ZeroDivisionError:
#     print("Cannot divide by zero")



# # 50. Write a program to create a simple class and object.
# """   A class is a blueprint for creating object    """
# class student:
#     def show(self):
#         print("Hello prince")
# obj = student()
# obj.show()




"""                            """



# # 51. Write a program to find the length of a string without using len().
# """  Count each char using a for loop      """
# text = "python"
# count = 0
# for ch in text:
#     count += 1
# print(count)



# # 52. Write a program to remove vowels from a string.
# """            REmove all vowels from a string          """
# text = "Python programing"
# result = ""
# for ch in text:
#     if ch.lower() not in "aeuio":
#         result += ch
# print(result)



# # 53. Write a program to count vowels and consonants.
# """         Use isalpha to ingnore space and count """
# text = "python"
# vowels = 0
# consonant = 0
# for ch in text:
#     if ch.isalpha():
#         if ch in "aeuio":
#             vowels += 1
#         else:
#             consonant += 1
# print(vowels, consonant)


# text = "python"
# vowel = 0
# cons = 0
# for i in text:
#     if i in "aeuio":
#         vowel += 1
#     elif i not in "aeuio":
#         cons += 1
# print(vowel, cons)



# # 54. Write a program to capitalize the first letter of each word.
# """        use the totle()       """
# text = "python interview questions"
# print(text.title())





# # 55. Write a program to replace a word in a string.
# """          use the replace()      """
# text = "I love Python"
# print(text.replace("Python","java"))



# # 56. Write a program to count the occurrence of a char.
# """           Use the count()        """
# text = "banana"
# print(text.count("a"))




# # 57. Write a program to concatenate two strings.
# """     Use the + operator     """
# str1 = "Hello"
# str2 = " Python"
# concate = str1 + str2
# print(concate)



# # 58. Write a program to convert a string to upper and lowercase.
# """           use upper and lower()           """ 
# text = "Python"
# print(text.upper())
# print(text.lower())



# # 59. Write a program to check a whether a string start with a given word and end.
# """     use the startswitch() and endswith()   """
# text = "Python Programming"
# print(text.startswith("Python"))
# print(text.endswith("Programming"))


"""                                  """




# # 61. Write a program to find the sum of all numbers using *args.
# """   *args allows a function to accept multiple arguments       """
# def add(*number):
#     print(sum(number))
# add(10,20,30,40)



# # 62. Write a program using **kwargs.
# """   **kwargs allows a function to accept keyword arguments      """
# def student(**details):
#     print(details)
# student(name="prince", age=21, city = "kanpur")




# # 63. Write a program to demonstrate local and global variables.
# """     a global variable is declared outside a function, while a local variable is declared inside a function    """ 
# x = 100
# def demo():
#     y = 50
#     print("Local: ",y)
#     print("Global: ",x)
# demo()



# # 64. Write a program to using a recursive function to print numbers from 1 to 5.
# """             A recursive function calls itself until the base condition is met           """
# def display(n):
#     if n > 5:
#         return 
#     print(n)
#     display(n + 1)
# display(1)


# # 65. Write a program using lambda function to find the cube of a number.
# """             a lambda function is an anonymous one-line function """
# cube = lambda x: x ** 3
# print(cube(5))



# # 66. Write a program using zip().
# """      zip() combines two or more iterable element by element          """
# names = ["A","B","C"]
# marks = [80, 90, 85]
# result = list(zip(names, marks))
# print(result)






# # 67. Write a program using enumerate() return both the index and the value.
# fruits = ["Apple","Banana","Mango"]
# for index, value in enumerate(fruits):
#     print(index, value)



# # 68. Write a program using any().
# """         any() returns true if at least one value is True        """
# number = [0,0,1,0]
# print(any(number))



# # 69. Write a program using all().
# """         all() returns True only if every value is true    """
# num = [1,14,10,2,44,0]
# print(all(num))





# # 70. Write a program to check whether a function is callable.
# def greet():
#     print("hello")
# print(callable(greet))




"""                   """


# # 71. write a program to create a simple generator.
# """      A generator uses the yield keyword to return values one by one instead of returning all values at once.        """
# def number():
#     yield 1 
#     yield 2
#     yield 3
# for i in number():
#     print(i)



# # 72. Write a program to create a custom iterator.
# """       An iterator is an object that implements __inter__() and __next__().    """
# class count:
#     def __init__(self):
#         self.num = 1

#     def __iter__(self):
#         return self

#     def __next__(self):
#         if self.num <= 3:
#             x = self.num
#             self.num += 1
#             return x
#         raise StopIteration
# obj = count()
# for i in obj:
#     print(i)



# # 73. Write a program using a decorator.
# """        A decorator adds extra functionality to an existing function without chaning its code        """
# def decorator(func):
#     def wrapper():
#         print("Before function")
#         func()
#         print("After function")
#     return wrapper
# @decorator
# def hello():
#     print("Hello")
# hello()



# # 74. Write a program to demonstrate a closure.
# """      A closure is an inner function that remembers variables from its outer function     """
# def outer(msg):
#     def inner():
#         print(msg)
#     return inner
# result = outer("Hello python")
# result()



# # 75. Write a program using reduce().
# """  reduce() applies a function repeatedly to reduce a sequence to a single value.      """
# from functools import reduce
# numbers = [1,2,3,4]
# result = reduce(lambda x, y: x + y, numbers)
# print(result)



# # 76. Write a program to write data to a file.
# """ Use open() with "w" mode to write data.         """
# file = open("student.txt", "w")
# file.write("Hello python\nhello kamni")
# file.close()
# print("Data written!")



# # 77. write a program to append data to a file.
# """          Use "a" mode to add data without removing existing content         """
# file = open("student.txt","a")
# file.write("\nWelcome in my life")
# file.close()
# print("Data Appended!")




# # 78. Write a program to handle multiple exceptions.
# """   A try block can have multiple except blocks to handle different errors            """
# try:
#     a = int(input("Enter a value: "))
#     b = int(input("Enter a value: "))
#     print(a/b)
# except ZeroDivisionError:
#     print("Division by zero")
# except ValueError:
#     print("value Error")


# # 79. Wrirea program to check whether an email is valid using regular expressions.
# """ Use the re module with re.match()     """
# import re
# email = "prince.professional.31@gmail.com"
# pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9-]+\.[a-zA-Z]{2,}$'
# if re.match(pattern, email):
#     print("Valid Email")
# else:
#     print("Invalid Email")



# # 80. Write a program to import and use the math module.
# """         A module is a file containing reusable functions and variables          """
# import math
# print(math.sqrt(25))



"""                         """




# # 81. Write a program to create a constructor.
# """ A constructor is a special method __init__() that is called automatically when an object is created      """
# class Student:
#     def __init__(self):
#         print("Constructor called")
# obj = Student()



# # 82. Write a program using a parameterized constructor.
# """ A parameterized constructor accepts values while creating an object      """
# class Student:
#     def __init__(self, name, age):
#         self.name = name
#         self.age = age
# obj = Student("Prince",22)
# print(obj.name)
# print(obj.age)




# # 83. Write a program to demonstrate single inheritance.
# """   A child class inherits properties and methods from a parent class.   """
# class Parent:
#     def show(self):
#         print("Parent Class")
# class child(Parent):
#     pass
# obj = child()
# obj.show()




# # 84. Write a program to demonstrate method overriding.
# "  Method overriding means redefining a parent class method in the child class.    "
# class Parent:
#     def show(self):
#         print("Parent")
# class child(Parent):
#     def show(self):
#         print("child")
# obj = child()
# obj.show()




# # 85. Write a program to demonstrate method overloading.
# """   Python does not support true method overloading. default arguments are commonly use instead.      """
# class Demo:
#     def add(self, a, b = 0):
#         print(a + b)
# obj = Demo()
# obj.add(10)
# obj.add(10,20)



# # 86. Write a program to demonstrate encapsulation.
# "   Encapsulation hides data using private variables (__variable).          "
# class Student:
#     def __init__(self):
#         self.__marks = 90
#     def show(self):
#         print(self.__marks)
# obj = Student()
# obj.show()




# # 87. Write a program to demonstrate polymorphism.
# "     Polymorphism allows the same method name to behave differently for different objects      "
# class Dog:
#     def sound(self):
#         print("Bark")
# class Cat:
#     def sound(self):
#         print("Meow")
# animals = [Dog(), Cat()]
# for animal in animals:
#     animal.sound()



# # 88. Write a program to demostrate abstraction.
# """         Abstraction hides implementation details using the ABC module       """
# from abc import ABC, abstractmethod
# class Shape(ABC):
#     @abstractmethod
#     def area(self):
#         pass
# class Square(Shape):
#     def area(self):
#         print("Area of square")
# obj = Square()
# obj.area()



# # 89. Write a program to demonstrate multiple inheritance.
# " A class can inherit from more than one parent class.      "
# class A:
#     def show1(self):
#         print("class A")
# class B:
#     def show2(self):
#         print("class B")
# class C(A,B):
#     pass

# obj = C()
# obj.show1()
# obj.show2()



# # 90. Write a program to use the super() function.
# "      super() is used to call the parent class constructor or methods       "
# class Parent:
#     def __init__(self):
#         print("Parent Constructor")
# class Child(Parent):
#     def __init__(self):
#         super().__init__()
#         print("Child consructor")
# obj = Child()



# # 91. Write a program to demostrate multilevel inheritance.
# " in multilevel inheritance, one class inherits from another class, and a third class inherits from the second class.  "
# class GrandParent:
#     def show1(self):
#         print("GrandParent")
# class Parent(GrandParent):
#     def show2(self):
#         print("Parent")
# class Child(Parent):
#     def show3(self):
#         print("Child")
# obj = Child()
# obj.show1()
# obj.show2()
# obj.show3()



# # 92. Write a program to demonstrate Hierarchical inheritance.
# "In hierarchical inheritance, multiple child classes inherit from the same parent class.  "
# class Parent:
#     def display(self):
#         print("Parent class")
# class Child1(Parent):
#     pass
# class Child2(Parent):
#     pass
# obj1 = Child1()
# obj2 = Child2()
# obj1.display()
# obj2.display()


# # 93. Write a program to demostrate hybrid inheritance.
# "  hybrid inheritance is a combination of two or more types of inheritance      "
# class A:
#     def showA(self):
#         print("Class A")
# class B(A):
#     def showB(self):
#         print("Class B")
# class C(A):
#     def showC(self):
#         print("Class C")
# class D(B,C):
#     pass
# obj = D()
# obj.showA()
# obj.showB()
# obj.showC()



# # 94. Write a program to demonstrate operator overloading.
# "    operator overloading allows operators like + to work with user-define object   "
# class Demo:
#     def __init__(self, value):
#         self.value = value
#     def __add__(self, other):
#         return self.value + other.value
# a = Demo(10)
# b = Demo(20)
# print(a + b)




# # 95. write a program to demonstrate the __str__() method.
# "   __str__() returns a readable string representation of an object.       "
# class Student:
#     def __str__(self):
#         return "Student object"
# obj = Student()
# print(obj)



# # 96. Write a program to demonstrate the __repr__() method.
# "  __repr__()  returns the official string representation of an object.        "
# class Student:
#     def __repr__(self):
#         return "Student()"
# obj = Student()
# print(obj)



# # 97. Write a program to demonstrate the difference between == and is.
# "    == compares values,  is compares memory locations(object identity)     "
# a = [1,2,3]
# b = [1,2,3]
# print(a == b)
# print(a is b)



# # 98. Write a program to demostrate shallow copy.
# "   a shallow copy create a new object but shares nested objects     "
# import copy
# lst1 = [[1,2], [3,4]]
# list2 = copy.copy(lst1)
# print(list2)



# # 99. write a program to demonstrate deep copy.
# "   A deep copy completely independent copies of all nested object       "
# import copy
# list1 = [[1,2],[3,4]]
# list2 = copy.deepcopy(list1)
# print(list2)



# # 100. Write a program to read a file using the with statement.
# "   The with statement automatically closes the file after use.      "
# with open("student.txt", "r") as file:
#     print(file.read())
#     file.close()




# # 101. write a program to find the max repeated characters.
# text = "vikasasdfgpriniiince"
# ch = {}
# for i in text:
#     if i in ch:
#         ch[i] += 1
#     else:
#         ch[i] = 1
# print(ch)
# max_char = max(ch, key=ch.get)
# print(max_char)

 

# # 102. write a program to revese the sentence.
# text = "the sky is blue"
# l = text.split()
# l = l[::-1]
# l = " ".join(l)
# print(l)

# # or

# str1 = "where are you"
# str2 = " "
# for i in str1:
#     str2 = i + str2
# print(str1)
# print(str2)


# # 103. write a proram to generate random password in string.
# import random
# import string
# def gen(length):
#     pas = " ".join(random.choices(string.ascii_letters + string.digits, k=length))
#     return pas
# print(gen(4))



# # write a program to count the vowels in string.
# def s_count(str):
#     vowels = "aeuio"
#     count = 0
#     for i in str:
#         if i in vowels:
#             count += 1
#     return count
# print(s_count("Prince"))


# #   or

# str = input("Enter the string: ")
# for i in str:
#     if i in "aeuio":
#         print(i, end=" ")


# # 104. write a program to convert string into list.
# text = "Where are you going"
# print(text.split())



# # 105. write a program to find the common letter between two string.
# def common_letter():
#     str1 = input("Enter the first str: ")
#     str2 = input("Enter the second str: ")
#     s1 = set(str1)
#     s2 = set(str2)
#     common = s1 & s2
#     print(common)
# common_letter()



# # 106. write a program to convert the list into string.
# list1 = ["a","b","c","d"]
# l = "".join(list1)
# print(l)



# # 107. Write a program to find the intersection of 2 list.
# def intersect(lst1, lst2):
#     l1 = set(lst1)
#     l2 = set(lst2)
#     intersections = l1.intersection(l2)
#     return list(intersections)
# x = [1,9,3,0]
# y = [1,2,3,4]
# res = intersect(x, y)
# print(res)



# # 108. write a program to find the common number in two list.
# def element(lst1, lst2):
#     common = []
#     count = 0
#     for i in lst1:
#         for j in lst2:
#             if(i == j):
#                 common.append(i)
#                 count = count + 1
#     print(common)
#     print(count)
# l1 = [2,4,5,6,7]
# l2 = [2,4,8,9,6]
# element(l1, l2)



# # 109. write a program to convert list into dict.
# def list_to_dict():
#     keys = [1,2,3,4]
#     values = ["one", "two","three", "four"]
#     result = dict(zip(keys, values))
#     print(result)
# list_to_dict()



# # 110. write a program to check existence of an item in tuple.
# tuple1 = ("eddies", "messi", "aran", "blake")
# if "aran" in tuple1:
#     print("Found")
# else:
#     print("Not Found")





# # 111. write a program to count the occurence of the tuple.
# def pre(tup, ele):
#     return tup.count(ele)
# tuple1 = (1,2,2,2,3,3,4,5,6)
# print(pre(tuple1, 2))





# # 112. write a program to remove a element from a tuple.
# def pre(tup, ele):
#     l = list(tup)
#     l.remove(ele)
#     return tuple(l)
# tuple1 = (1,2,3,4)
# print(pre(tuple1, 3))




# # 113. write a program to sort a tuple.
# def pre(tup):
#     return tuple(sorted(tup))
# tuple1 = (5,6,8,3,2,1)
# print(pre(tuple1))



# # 114. write a program to find the min max value from dict. print all keys, values and both.
# fruits = {"apple":110, "orange":230, "banana":400, "payaya":600}
# print("Min value key: ",min(fruits))
# print("Max vaue key: ", max(fruits))
# print(fruits.keys())
# print(fruits.values())
# print(fruits.items())



# # 115. write a program to create a list comprehension.
# x = [i for i in range(10)]
# x = [i for i in range(10) if (i <= 5)]
# print(x)



# # 116. count the frequency of char in a string.
# text = "hello"
# freq = {ch: text.count(ch) for ch in set(text)}
# print(freq)




# # 117. reverse words in a sentence.
# s = "hello python"
# rev = " ".join(s.split()[::-1])
# print(rev)


# # 118. find the most frequent element in a list
# lst = [1,2,3,4,3,3,3,3,2]
# most = max(set(lst), key=lst.count)
# print(most)




# # 119. find the first non repeating char
# str = "swiss"
# for char in str:
#     if str.count(char) == 1:
#         print(char)
#         break



# # 120. find the substring of a string
# str = "abc"
# sub = [str[i:j] for i in range(len(str)) for j in range(i + 1, len(str) + 1)]
# print(sub)



# # 121. merge two sorted list
# list1 = [1,2,3,4]
# list2 = [2,4,6,8]
# merge = sorted(list1 + list2)
# print(merge)



# # 122. flatten a nested list
# nested = [[1,2], [3,4], [5]]
# flat = [item for sublist in nested for item in sublist]
# print(flat)




# # 123. list comprehension with condition.
# result = [x for x in range(10) if x%2 == 0]
# print(result)






# # 124. using zip to combine two lists.
# names = ["a","b","c"]
# score = [90, 80, 70]
# combine = dict(zip(names, score))
# print(combine)




# # 125. count vowel in string.
# str = "hello vikas bhai"
# vowels = "AEUIOaeuio"
# count = sum(1 for char in str if char in vowels)
# print(count)




# # 126. convert celsius to fahrenheit: 0 celsius = 32 fahrenheit.
# # celsius = int(input("Enter temperature in celsius: "))
# celsius = 5
# fahrenheit = (celsius * (9 / 5)) + 32
# print("The converted value is", fahrenheit, "Fahrenheit")



# # 127. check if a number is positive, negative or 0.
# # num = int(input("Enter a number here: "))
# num = 5
# if num > 0:
#     print("It is a positive number")
# elif num == 0:
#     print("It is zero")
# else:
#     print("It is a negative number")