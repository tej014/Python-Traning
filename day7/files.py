# read operations
f = open("demo.txt" , "+r")

data = f.read()   #--->read entire file
print(data)
f.close()

f = open("demo.txt" , "+r")
x = f.read(5)     #----> we can specify number of characters
print(x)
f.close()

f = open("demo.txt" , "+r")
line1 = f.readline()
print(line1)
line2 = f.readline()
print(line2)
lines = f.readlines()
print(lines)

############# write operations

f = open("write.txt" , "w")
f.write("this is new over writed text")
f.close()
f = open("write.txt" , "r")
z = f.read()
print(z)
f.close()

#append in flie

f = open("write.txt","a")
f.write("\nnew line appended")
f.write("\n another line added")
f.close()

# you dont have file and you write a file it will create automatically and for append also

f = open("new.txt","r+") #------> override from starting r+,a+
f.write("first second")
print(f.read())
f.close()

# Mode,Operations,Pointer Position,Truncates Existing Data?
# 'r+',Read + overwrite,Start of file,No
# 'w+',Write + read,Start (after clearing),Yes
# 'a+',Append + read,End of file,No

f = open("withsyntax.py","w")
f.close()