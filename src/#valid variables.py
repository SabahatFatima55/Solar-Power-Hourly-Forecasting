#valid variables
x=5
X='b'
y=0.12
z=9.00
d='a'

#checking type of variable
#print(type(x))
#print(type(X))
#print(type(y))
#print(type(z))
#print(type(d))


#invalid variables
#x=#
#z=@
#c=$
#E=3.b
#4X=6.5

#a,b,c=12,45,78
#print(a,b,c)

#x=y=z=2
#print(x,y,z)

#x=100
#print(x)
#del(x)
#print(x)

#a=10
#b=3.14
#c=2

#string
text="Machine learning "
print(type(text))
numbers=[1,2,3,4]
numbers.append(5)
print(numbers)


coordinates=(10,20,30)
print(coordinates)



my_set={1,2,3,3,4}
print(my_set)
frozen=frozenset(my_set)

student={"name":"sabhat", "age":20, "course":"AI" ,  "Reg_no":55}
print(student["name"])

student={"name":"sabhat, fatima, Alishba", "age":"20, 30, 40" ,"course":"AI, ML ,DL" ,  "Reg_no":55}
print(student["age"])

x=True
y=False
print(type(x))

byte_data=b"AI"
print(type(byte_data))
byte_datad=b"055"
print(type(byte_datad))

mutable_bytes=bytearray([65,66,98])
mutable_bytes[0]=68 
print(mutable_bytes)

x=10
print(x)
y=float(x)
z=str(x)
print(x,y)
print(type(y))
print(type(z))

list=[12,13,14,15,16]
print(list)
list.append(7)
print(list)
list[:3]
print(list)
list.sort()
print(list)

coordinates=(10,20,30)
single_value_tuple=(42,)

print(coordinates[1])
print((len(coordinates)))


my_set={1,2,3,4,5}
my_set.add(6)
my_set.remove(3)

set1={2,5,7,8}
set2={1,3,6,7,8}

print(set1 | set2 ) #Union 
print(set1 & set2 ) #Intersection
print(set1 - set2 ) #difference

student={"name":"sabhat", "age":20, "course":"AI" ,  "Reg_no":55}
print(student["name"])
student["grade"]="A"
del student["age"]
for key, value in student.items():
 print(key, ":", value)

#Arrays
import array
arr=array.array('i', [1,2,3,4,5])
print(arr)

print(arr[0])
arr.append(6)
arr.remove(6)
arr[1] = 10
for num in arr:
     print(num)

#Conditional Statements
#if_______________:
 #indent

age=20
if age < 18:
   print("You are minor")
elif age >= 18 and age < 60:
   print("You are minor")
if age < 18:
   print("You are minor")


marks=100
Grade="A,B,C,D,F"
if marks < 50:
   Grade ="F"
elif marks >= 50 and marks < 60:
   Grade ="D"
elif marks >= 60 and marks < 70:
   Grade ="C "
elif marks >= 70 and marks < 80: 
   Grade ="B"
elif marks >= 80 and marks < 100: 
   Grade ="A"
else:
   print("wrong input")
   print("Your grade is:", Grade)

   
for i in range(11):
   print("2*", i ,"=", 2*i)


count=0
while count < 5:
   print("count:" , count)
   count += 1