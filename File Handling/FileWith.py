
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
with open(path, "r") as file:
    data = file.read()
    print(data)


# Append data
with open(path, "a") as file:
    file.write('\nWelcome to programming!!!')


# Read updated file
with open(path, "r") as file:
    data1 = file.read()
    print(data1)
