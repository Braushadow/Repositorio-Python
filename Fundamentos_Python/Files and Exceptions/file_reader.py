import os
filename = 'pi_million_digits.txt'
os.system("cls")
with open(filename) as file_object:  #Abrir el archivo para leerlo
    #contents = file_object.read()  -> Leer el contenido del archivo e imprimirlo
    #print(contents)        
    #for line in file_object:    # -> Leer el archivo linea por linea
        #print(line.rstrip())
    lines = file_object.readlines()

pi_string = ''
for line in lines:
    pi_string += line.strip()

birthday = input("Please enter your birthday in the form mmddyy:")
if birthday in pi_string:
    print("Your birthday appears in the first million digits of pi!!")
else:
    print("Sorry, your birthday don´t appear in the first million digits of pi :(") 

print(f"{pi_string[:52]}...")
print(len(pi_string))
