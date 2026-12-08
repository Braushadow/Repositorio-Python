filename = 'guest.txt'
filename2 = 'guest_book.txt'
filename3 = 'responses.txt'
#name = input("Please enter your name: ")
name = True

while name:
    name = input("Please enter your name (If you want to stop, enter exit): ")
    if(name == "exit"):
        break
    with open(filename2, 'a') as file_object:
        file_object.write(name + "\n")
    print(f"{name} has been added to the list of guests\n")


people = True
while people:
    people = input("Why do you like programming? (If you want to stop, enter exit): ")
    if (people == "exit"):
        break
    with open(filename3, 'a') as file_object:
        file_object.write(name + "\n")

