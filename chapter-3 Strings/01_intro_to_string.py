# strings-a sequence of characters enclosed within quotes

# there are three ways in which we can create a string

a="subham"
b='subham'
c='''subham'''#this is for multi line string

# string is immutable in nature that means once created we cannot change it

# how to slice a string

len = len(a)

print(len)

nameshort = a[0:3] #alphabet will start from 0 and continue till 3(excluding 3)

#string=a[index_start:index_end](index_end = last index is not included)

print(nameshort)

char1=a[1]#prints character 1

#to move a paricular line up and down use alt + up/down arrow key to move it

print(char1,type(char1))

# negative slicing s=-6,u=-5,b=-4,h=-3,a=-2,m=-1 starts from -ve of length of the original string and goes till 

char2=a[-6:-1]

char21=a[-6:]#to print the complete string in negative

char3=a[:5]#is equal to a[0:5]

char4=a[1:]#is equal to a[1:6]

print(char2,char3,char4)

#slicing with skip values

d="donkey"

char5=d[0:4:2] 

print(char5)