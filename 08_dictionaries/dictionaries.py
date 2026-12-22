# # 1
# dict={
#     "name":"shruti",
#     "age":20,
#     "city":"hyderabad",
#     "marks":95.5

# }
# print(dict["name"])
# print(dict["age"])
# print(dict["city"])
# print(dict["marks"])
# # 2
# dict={
#     "name":"shruti",
#     "age":20,
#     "city":"hyderabad",
#     "marks":95.5

# }
# dict["college"]="ABC college"
# print(dict)
# new_dict={"name":"rahul"}
# dict.update(new_dict)
# print(dict)
# del dict["city"]
# print(dict)
# # 3
# dict={
#     "name":"shruti",
#     "age":20,
#     "city":"hyderabad",
#     "marks":95.5
# }
# if "name" in dict:
#         print("exists")
# else:
#         print("not exists")
# # 4
# person = {
#     "name": "Ravi",
#     "age": 25,
#     "city": "Delhi",
#     "country": "India"
# }
# for keys in person.keys():
#     print(keys)
# print( )
# for values in person.values():
#     print(values)
# print( )
# for keys,values in person.items():
#     print(keys,values)
# # 5
# sum=0
# marks={
#     "physics":98,
#     "maths":97,
#     "science":95,
#     "english":91,
#     "biology":94
# }
# for values in marks.values():
#     sum=sum+values

# average=sum/len(marks)

# print(sum)
# print(average)
# # 6
# marks = {"Rahul": 85, "Amit": 92, "Priya": 78, "John": 95}
# higher=marks["Rahul"]
# for val in marks.values():
#     if val >higher:
#         higher=val
# print(higher)
# # 7
# count=0
# marks={
#     "physics":98,
#     "maths":97,
#     "science":95,
#     "english":91,
#     "biology":94
# }
# for val in marks.values():
#     if val>50:
#         count=count+1
# print(count)
# # 8
# marks={
#     "physics":77,
#     "maths":60,
#     "science":43,
#     "english":45,
#     "biology":34
# }
# new_dict={}
# for keys,values in marks.items():
#     if values>50:
#         new_dict.update({keys:values})
# print(new_dict)
# # 9
# marks={
#     "physics":77,
#     "maths":60,
#     "science":43,
#     "english":45,
#     "biology":34
# }
# largest=marks["physics"]
# second_largest=None
# for val in marks.values():
#     if val>largest:
#         second_largest=largest
#         largest=val
#     elif val<largest and (second_largest is None or  val>second_largest):
#         second_largest=val

# print(second_largest)
# # 10
# marks={
#     "physics":77,
#     "maths":60,
#     "science":43,

# }
# mark={
#     "english":91,
#     "biology":94
# }
# student_marks={}
# for keys,values in marks.items():
#     student_marks.update({keys:values})
 
# for key,value in mark.items():
#     student_marks.update({key:value})

# print(student_marks)
# 11
# dict = {}
# str="programming"
# for i in str:
#     if i in dict:
#         dict[i]=dict[i]+1
#     else:
#         dict[i]=1

# print(dict)
# 12
# freq={}
# list=[2,3,2,5,6,2,8,4,6,8,9,4,5]
# for i in list:
#     if i in freq:
#         freq[i]=freq[i]+1
#     else:
#         freq[i]=1

# print(freq)
# # 13
# products={
#     "redmi": 5000,
#     "oppo":2000,
#     "viv0":2500,
#     "iphone":8000

# }
# highest_value=products["redmi"]
# highest_key="redmi"
# for key,value in products.items():
#     if value>highest_value:
#         highest_value=value
#         highest_key=key
# print(highest_key,highest_value)
# 14
# marks={
#     "physics":77,
#     "maths":60,
#     "science":43,
#     "english":45,
#     "biology":34
# }

# subjects={
#     "maths":60,
#     "hindi":95,
#     "biology":34,
#     "social":85,
#     "english":45
# }
# for i in marks.keys():
#     for j in subjects.keys():
#         if i==j:
            # print(i)
# 15
# marks={
#     "physics":77,
#     "maths":60,
#     "science":43,
#     "english":45,
#     "biology":34
# }

# subjects={
#     "maths":60,
#     "hindi":95,
#     "biology":34,
#     "social":85,
#     "english":45
# }
# dict_same={}
# for i,j in marks.items():
#     for m,n in subjects.items():
#       if i==m and j==n:
#          dict_same[i]=j

# print(dict_same)
# 16
# student = {
#     "name": "Rahul",
#     "age": 21,
#     "city": "Hyderabad"
# }
# dict={}
# for key,value in student.items():
#     dict[value]=key
    
# print(dict)
# 17
# marks={
#     "physics":77,
#     "maths":60,
#     "science":43,
#     "english":45,
#     "biology":34
# }
# dict={}
# for key,value in marks.items():
#     if value>=50:
#         dict[key]=value

# print(dict)
# 18
# student={}
# keys=["name","age","cgpa","roll no"]
# values=["shruti",20,9.5,"j3"]
# for i,j in zip(keys,values):
#     student[i]=j



# print(student)
# 19
# marks={
#     "physics":50,
#     "maths":30,
#     "science":43,
#     "english":45,
#     "biology":34,
#     "social":43,
#     "telugu":45,
# }
# seen=[]
# duplicate=[]
# for key,value in marks.items():
#     if value in seen:
#         if value not in duplicate:
#             duplicate.append(value)
#     else:
#         seen.append(value)

# print(duplicate)
# print(seen)
# 20
# marks = {
#     "physics": 77,
#     "maths": 60,
#     "science": 43,
#     "english": 45,
#     "biology": 34
# }

# order_by = {}

# while len(marks) > 0:

#     smallest_value = None
#     smallest_key = None

#     for keys, values in marks.items():
#         if smallest_value is None or values < smallest_value:
#             smallest_value = values
#             smallest_key = keys

#     order_by[smallest_key] = smallest_value

#     del marks[smallest_key]

# print(order_by)
# 21
# students = {
#     "student1": {"name": "Rahul", "age": 21, "marks": 85},
#     "student2": {"name": "Shruti", "age": 20, "marks": 92},
#     "student3": {"name": "Amit", "age": 22, "marks": 78},
#     "student4": {"name": "Priya", "age": 21, "marks": 65}
# }

# for keys,values in students.items():
#     print(values["name"],values["marks"])
# 22
# students = {
#     "student1": {"name": "Rahul", "age": 21, "marks": 85},
#     "student2": {"name": "Shruti", "age": 20, "marks": 92},
#     "student3": {"name": "Amit", "age": 22, "marks": 78},
#     "student4": {"name": "Priya", "age": 21, "marks": 65}
# }
# highest=0
# student_name=""
# for keys,values in students.items():
#     if values["marks"]>highest:
#         highest=values["marks"]
#         student_name=values["name"]

# print(student_name,highest)
# 23
# students = {
#     "student1": {"name": "Rahul", "age": 21, "marks": 85},
#     "student2": {"name": "Shruti", "age": 20, "marks": 92},
#     "student3": {"name": "Amit", "age": 22, "marks": 78},
#     "student4": {"name": "Priya", "age": 21, "marks": 65}
# }
# sum=0
# for keys,values in students.items():
#     sum=sum+values["marks"]

# print(sum)
# average=sum/4
# print(average)
# 24
# students = {
#     "student1": {"name": "Rahul", "age": 21, "marks": 85},
#     "student2": {"name": "Shruti", "age": 20, "marks": 92},
#     "student3": {"name": "Amit", "age": 22, "marks": 78},
#     "student4": {"name": "Priya", "age": 21, "marks": 65}
# }
# new_dict={}
# for keys,values in students.items():
#     if values["marks"]>80:
#         new_dict[keys]=values

        
# print(new_dict)
# 25
students = {
    "student1": {"name": "Rahul", "age": 21, "marks": 85},
    "student2": {"name": "Shruti", "age": 20, "marks": 92},
    "student3": {"name": "Amit", "age": 22, "marks": 78},
    "student4": {"name": "Priya", "age": 21, "marks": 65}
}
highest_marks=0
student_name=""
second_highest=None
second_highest_name=""
for keys,values in students.items():
    if values["marks"]>highest_marks:
        second_highest=highest_marks
        highest_marks=values["marks"]
        second_highest_name=student_name
        student_name=values["name"]
    elif values["marks"]<highest_marks and (second_highest is None or values["marks"]>second_highest):
        second_highest=values["marks"]
        second_highest_name=values["name"]

print(second_highest)
print(second_highest_name)