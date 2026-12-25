# To create File

"""file = open('data.txt', 'w')        # data.txt is created outside the File Handling folder because Python is using your current working directory (project root) instead of the script's folder.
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
file = open('File Handling/data.txt', 'r')
data = file.read()
print(data)
file.close()


# Append data
file = open('File Handling/data.txt', 'a')
file.write('\n Welcome to programming!!!')
data = file.read()
print(data)
file.close()