user_input = input("Enter value: ")

if user_input.lower() in ["true", "false"]:
    value = user_input.lower() == "true"
    print("Boolean")
    print(type(value))

elif user_input.isdigit():
    value = int(user_input)
    print("Integer")
    print(type(value))

elif user_input.replace('.', '', 1).isdigit():  
    value = float(user_input)
    print("Float")
    print(type(value))

else:
    print("String")
    print(type(user_input))

