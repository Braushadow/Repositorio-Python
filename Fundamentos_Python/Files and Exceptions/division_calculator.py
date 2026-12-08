print("Give me two numbers, I will divide them")
print("Enter q to quit")

while True:
    first_number = input("Please enter the first number:")
    if(first_number =='q'):
        break
    second_number = input("Please enter the second number:")
    if(second_number == 'q'):
        break
    try:
        answer = int(first_number) / int(second_number)
    except ZeroDivisionError:
        print("You can´t divide by Zero!!")
    else:
        print(answer)
