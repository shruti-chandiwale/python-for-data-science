# set methods
# nums={1,2,2,3,4,5,5}
# print(nums)
# print(type(nums))
# set1=set()
# set1.add(1)
# set1.add(2)
# set1.add(3)
# set1.update([4,5,6])
# set1.remove(1)            
# set1.pop()
# set1.discard(7)
# print(set1)
# set operations
# a={1,2,3}
# b={3,4,5}
# print(a|b)
# print(a&b)
# print(a-b)
# print(a^b)
# print(a.union(b))
# print(a.intersection(b))
# print(a.difference(b))
# print(a.symmetric_difference(b))
# # 1
# numbers = [10, 20, 30, 10, 40, 20, 50, 30]
# nums=set(numbers)
# print(nums)
# # 2
# a = {10, 20, 30, 40, 50}
# b = {30, 40, 50, 60, 70}
# print(a&b)
# # 3
# a = {1, 2, 3, 4, 5}
# b = {4, 5, 6, 7, 8}
# print(a^b)
# # 4
# required = {1, 2, 3, 4, 5, 6, 7}
# available = {1, 2, 4, 5, 7}
# print("missing:",required-available)
# # 5
# a = {1, 2, 3}
# b = {1, 2, 3, 4, 5, 6}
# print(a<=b)
# print(a<b)
# print(a>=b)
# print(a>b)
# # 6
# a = [10, 20, 30, 40, 50]
# b = [30, 40, 50, 60, 70]
# set1=set(a)
# set2=set(b)
# print(set1&set2)
# # 7
# a = {1, 2, 3, 4, 5}
# b = {4, 5, 6, 7, 8}
# print(a^b)
# # 8
# a = {1, 2, 3}
# b = {1, 2, 3, 4, 5, 6}
# print(a<=b)
# # 9
# a = [10, 20, 30, 40, 50]
# b = [20, 40, 60, 80, 100]
# a1=set(a)
# b1=set(b)
# print(a1&b1)
# # 10
# a = {1, 2, 3, 4, 5, 6}
# b = {4, 5, 6, 7, 8, 9}
# print(a-b)
# # 11
# a = {10, 20, 30}
# b = {40, 50, 60}
# print(a.isdisjoint(b))
# # 12
# a = {1, 2, 3, 4, 5}
# b = {3, 4, 5, 6, 7}
# print(a-b)
# # 13
# python_students = {"Ram", "Sam", "John", "Raj"}
# java_students = {"Sam", "John", "David", "Krish"}
# # Students learning both languages
# print(python_students&java_students)
# # Students learning only Python
# print(python_students-java_students)
# # Students learning only Java
# print(java_students-python_students)
# #Total unique students
# print(python_students|java_students)
# # PYHTON STRINGS
# # 1
# text = "python"
# print(text[::-1])
# # 2
# text = "programming"
# print(len(text))
# # 3
# text = "Hello Python"
# print(text.upper())
# print(text.lower())
# print(text.title())
# # 4
# text = "programming"
# v="aeiou"
# count=0
# for char in text.lower():
#     if char in v:
#         count+=1

# print(count)
# # 5
# text = "madam"
# rev=text[::-1]
# if text==rev:
#     print("palindrome")
# else:
#     print("not palindrome")
# # 6
# text = "Python is very interesting"
# print(len(text.split()))
# print(len(text.replace(" ","")))
# # 7
# text = "Python is very interesting"
# count=0
# text=text.replace(" ","")
# for i in text:
#     count+=1
   
# print(count)
# # 8
# text = "Python is very interesting"
# text=text.replace(" ","")
# print(text)
# # 9
# text = "programming"
# dict={}
# for i in text:
#     if i in dict:
#         dict[i]+=1
#     else:
#         dict[i]=1

# print(dict)
# 10
text="programming"
seen=set()
for char in text:
    if char in seen:
        print(char)
    else:
        seen.add(char)