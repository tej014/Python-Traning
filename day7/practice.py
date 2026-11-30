# replace Java with Python
with open("lala.txt","+r") as f:
    data = f.read()
    print(data)

newdata = data.replace("Java","Python")
print(newdata)

with open("lala.txt","w") as f:
    f.write(newdata)
f.close()

# find learning word in the txt life

with open("lala.txt", "r") as f:
    data = f.read()
    print(data)

if data.find("learning") != 1:
    print("found")
else:
    print("not found")

# find word exist on which line

def check_word_exist():
    word = "learning"
    line_no = 1
    data = True
    with open("lala.txt","r") as f:
        while data:
            data = f.readline()
            if word in data:
                print(line_no)
                return
            line_no = line_no + 1
    return -1
            

check_word_exist()



