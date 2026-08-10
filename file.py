file = open("test.txt", "r")
content = file.read(10)
print(file.readline())
# readlines() returns alist
print(content)

for line in file:
    print(line.strip())

file.close()

newfile = open("newfile.txt", "w")
newfile.write("Bilal\n")
newfile.write("Butt\n")

newfile.close()

#no close() with with
with open("test.txt", "r") as file:
    content = file.read()

print(content)