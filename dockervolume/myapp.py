# Take user input
user_name = input("Enter your name to store in file or press Enter to proceed: ")

# If user enters a name, store it
if user_name:
    with open("user_info.txt", "a") as file:
        file.write(user_name + "\n")

# Ask if user wants to see stored names
show_info = input("Do you want to see all user names? y/n: ")

if show_info.lower() == "y":
    try:
        with open("user_info.txt", "r") as file:
            content = file.readlines()

        print("\nStored User Names:")
        for line in content:
            print(line.strip())

    except Exception as e:
        print("Error:", type(e)._name_)

else:
    print("Okay, exiting program.")