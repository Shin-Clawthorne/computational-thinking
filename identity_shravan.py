
# VERSION 2

#integers
a = 10
print("integer before: " , id(a))
a = 20
print("integer after: " , id(a))
#float
b = 298.90
print("float before: " , id(b))
b = 332.44
print("float after: " , id(b))
#string
s = "ohayo!"
print("string before: " , id(s))
s = "moshi moshi!!"
print("string after: " , id(s))

#list
l = [1,2,3,4,5]
print("list before: " , id(l))
l = [12,32,432,534,32]
print("list after direct assignment: " , id(l))
l.append(879)
print("list after appending: " , id(l))