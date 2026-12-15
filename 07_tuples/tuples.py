# 1
nums=(1,2,3,4,5)
print(nums)
# 2
tup=(18,"shruti",99.9,True)
print(tup)
print(type(tup))
# 3
nums=(1,2,3,4,5)
first_el=nums[0]
last_el=nums[-1]
print(first_el)
print(last_el)
# 4
nums=(1,2,3,4,5)
for i in nums:
    print(i)
# 5
nums=(1,2,3,4,5)
print(len(nums))
# 6
tup=(2,4,6,8,10,12)
target=10
found=False
for i in tup:
    if i==target:
        found=True
if found:
    print("found")
else:
    print("not found")
# # 7
nums=[2,2,2,2,2]
sum=0
for i in nums:
    sum=sum+i

print(sum)
# 8
tup=(2,4,6,8,10,12)
max=tup[0]
min=tup[0]
for i in tup:
    if i>max:
        max=i
    elif i<min:
        min=i

print(max)
print(min)
# 9
nums=(2,3,5,7,2,6,5,8,2,4,2,6,9)
print(nums.count(2))
# 10
tup=(2,4,6,8,10,12)
print(tup.index(2))
# 11
tup=(6,12,18,24,30)
tupl=tup[0:3]
print(tupl)
# 12
tup1=(2,4,6,8,10,12)
tup2=(6,12,18,24,30)
print(tup1+tup2)
# 13
nums=(10,20,30)
result=nums*3
print(result)
# 14
list=[98,99,89,90,94]
print(tuple(list))
# 15
tup=(2,4,6,8,10,12)
print(list(tup))
nums=(2,3,5,7,2,6,5,8,2,4,2,6,9)
unique=[]
for i in nums:
    if i not in unique:
        unique.append(i)
print(unique)
print(tuple(unique))
# 16
tup=(98,94,97,93,100)
max_value=tup[0]
for i in tup:
    if i>max_value:
        max_value=i
print(max_value)
# 17
tup = (10, 10, 10, 10)
largest=tup[0]
second=None
for i in tup:
    if i>largest:
        second=largest
        largest=i
    elif i<largest and (second is None or i>second):
        second=i
print(second)
# 18
nums=(2,3,5,7,2,6,5,8,2,4,2,6,9)
count1=0
count2=0
for i in nums:
    if i%2==0:
        count1=count1+1
    else:
        count2=count2+1
print(count1)
print(count2)
# 19
tup=(45,56,27,23,44,29,88,34)
even=[]
for i in tup:
    if i%2==0:
        even.append(i)
print(even)
print(tuple(even))
# 20
nums=(6,12,18,24,30)
tup=list(nums)
tup[0],tup[-1]=tup[-1],tup[0]
tup[1],tup[-2]=tup[-2],tup[1]
print(tuple(tup))
# Approach 2
nums=(6,12,18,24,30)
tup=list(nums)
start=0
end=len(tup)-1
while start<end:
        tup[start],tup[end]=tup[end],tup[start]
        start+=1
        end-=1

print(tuple(tup))
# 22
str=(1,2,1)
rev=str[::-1]
if str==rev:
    print("palindrome")
else:
    print("not palindrome")
# 23
nums=(2,3,5,7,2,6,5,8,2,4,2,6,9)
counted=[]
for i in nums:
    if i not in counted:
        frequency=nums.count(i)
        print(i,"appears",frequency,"times")
        counted.append(i)
# 24
tup1=(2,4,6,8,10,12)
tup2=(4,8,12,16,20)
common=[]
for i in tup1:
    for j in tup2:
        if i==j and i not in common:
            common.append(i)

print(common)


