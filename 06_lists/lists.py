# 1
# nums=[98,99,89,90,94,]
# print(nums)
# 2
# names=["teju","kavya","harshu","anju","shruti"]
# print(names[0],",",names[4])
# 3
# numbers=[10, 20, 30, 40, 50]
# print(numbers[0])
# print(numbers[1])
# print(numbers[2])
# print(numbers[3])
# print(numbers[4])
# 4
# list=[98,99,89,90,94,]
# print(list)
# list[1]=100
# print("after updating:",list)
# 5
# nums=[12,23,45,34,76,56,47,21]
# print(len(nums))
# 6
# numbers=[10, 20, 30, 40, 50]
# print(numbers)
# print(numbers.append(60))
# 7
# nums=[15,25,34,35,45]
# nums.insert(2,21)
# print(nums)
# 8
# list_nums=[10,20,30,40,50]
# list_nums.remove(30)
# print(list_nums)
# 9
# numbers=[34,76,56,47,21]
# for el in numbers:
#     print(el)
# 10
# numbers=[10, 20, 30, 40, 50]
# sum=0
# for el in numbers:
#     sum=sum+el
# print(sum)
# 11
# numbers=[10, 20, 30, 40, 50]
# largest=numbers[0]
# for el in numbers:
#     if el>largest:
#         largest=el
# print(largest)
# 12
# numbers=[10, 20, 30, 40, 50]
# smallest=numbers[0]
# for el in numbers:
#     if el<smallest:
#         smallest=el
# print(smallest)
# 13
# numbers=[10, 20, 30, 40, 50, 17, 15]
# count_even=0
# count_odd=0
# for el in numbers:
#     if el%2==0:
#         count_even=count_even+1
#     if el%2!=0:
#         count_odd=count_odd+1
# print("count of even numbers:",count_even)
# print("sount of odd numbers:",count_odd)
# 14
# nums=[-2,0,2,-3,3,0,-4,4,-5,5]
# positive=0
# negative=0
# zeroes=0
# for e in nums:
#     if e>0:
#         positive=positive+1
#     elif e<0:
#         negative=negative+1
#     else:
#         zeroes=zeroes+1
# print("count of postive number:",positive)
# print("count of negative numbers:",negative)
# print("count of zeroes:",zeroes)
# 15
# numbers=[10, 20, 30, 40, 50, 17, 15]
# target=100
# found=False
# for el in numbers:
#     if el==target:
#         found=True

# if found:
#     print("found")
# else:
#     print("not found")
# 16
# list=[54,22,38,90,36,58,69]
# for el in list:
#     if el>50:
#         print(el)
# 17   
# numbers=[54,22,38,90,36,58,69]
# numbers[0],numbers[-1]=numbers[-1],numbers[0]
# numbers[1],numbers[-2]=numbers[-2],numbers[1]
# numbers[2],numbers[-3]=numbers[-3],numbers[2]
# print(numbers)
# 18
# numbers=[54,22,38,90,36,58,69]
# largest=numbers[0]
# second_largest=None
# for el in numbers:
#     if el>largest:
#         second_largest=largest
#         largest=el
#     elif el<largest and (second_largest is None or el>second_largest):
#         second_largest=el
       
# print(second_largest)
# 19
# nums=[10,10,25,20,10,30,15,10]
# num=10
# count=0
# for i in nums:
#     if i==num:
#         count=count+1

# print(count)
# 20
# nums=[10,10,25,20,10,30,20,25,15,10]
# unique=[]
# for i in nums:
#     if i not in unique:
#         unique.append(i)

# print(unique)
# 21
# nums=[10,10,25,20,10,30,20,25,15,10]
# even=[]
# for el in nums:
#     if el%2==0:
#         even.append(el)
# print(even)
# 22
# numbers=[100,99,83,97,91]
# nums=[99,83,77,100,86]
# com=[]
# for i in numbers:
#     for j in nums:
#         if i==j:
#             com.append(i)
# print(com)
# 23
# nums=[20,30,45,12,45,7,9,8,46]
# even_nums=[]
# odd_nums=[]
# for i in nums:
#     if i%2==0:
#         even_nums.append(i)
#     else:
#         odd_nums.append(i)

# print(even_nums)
# print(odd_nums)
# 24
alp=[1,2,1]
rev_alp=alp.copy()
rev_alp.reverse()
if alp==rev_alp:
    print("palindrome")
else:
    print("not palidrome")