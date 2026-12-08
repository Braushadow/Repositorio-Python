filename = 'learning_python.txt'

with open(filename) as file_object:
    contents = file_object.read()
    print(contents.replace('python', 'C'))

print("\n")
with open(filename) as file_object:
    lines = file_object.readlines()

for line in lines:
    print(line.strip())