#to accept marks of 6 student and display them in sorted manner

list=[]

s1=int(input("enter the mark of student:"))
list.append(s1)
s2=int(input("enter the mark of student:"))
list.append(s2)
s3=int(input("enter the mark of student:"))
list.append(s3)
s4=int(input("enter the mark of student:"))
list.append(s4)
s5=int(input("enter the mark of student:"))
list.append(s5)
s6=int(input("enter the mark of student:"))
list.append(s6)

list.sort()

print(list)