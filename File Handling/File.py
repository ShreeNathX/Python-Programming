
# To create File

"""file = open('data.txt', 'w')        
file.write('Name : Rahul \n')
file.write('Marks : 80')
file.close()"""


# To create file in script folder
import os

folder = os.path.dirname(__file__)
path = os.path.join(folder, "data.txt")

with open(path, "w") as file:
    file.write("Hello World")


# Read a file
file = open(path, 'r')
data = file.read()
print(data)
file.close()


# Append data
file1 = open(path, 'a')
file1.write('\nWelcome to programming!!!')
file1.close()


# Read updated file
file2 = open(path, 'r')
data1 = file2.read()
print(data1)
file2.close()
