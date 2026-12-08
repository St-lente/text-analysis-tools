def welcomeUser():
    # Welcome User
    print("\nWelcome to text analysis tool, i will mine and analyze \nany body of text from any file given to me")


# Get Username
def usernameInput():
    # print message prompting users to input their username    
    usernameFromInput = input("\nTo Begin, Please enter your username:\n")

    usernameGreaterThan5Char = not len(usernameFromInput) < 5
    print(f"Greater than 5 Characters: {usernameGreaterThan5Char}")

    usernameIsAlphanumeric = usernameFromInput.isalnum()
    print(f"Alphanumeric: {usernameIsAlphanumeric}")

    UsernameDoesNotStartWithNumber = not usernameFromInput[0].isdigit()
    print(f"Does Not Start with Number: {UsernameDoesNotStartWithNumber}")

    UsernameDoesNotContainSpaces = " " not in usernameFromInput
    print (f"Does Not Contain Spaces: {UsernameDoesNotContainSpaces}")

    usernameIsvalid = usernameGreaterThan5Char and usernameIsAlphanumeric and UsernameDoesNotStartWithNumber and UsernameDoesNotContainSpaces

    if not usernameIsvalid:
        print("Your username must be at least 5 characters long\nMust be Alphanumerical only(A-Z,a-z,0-9)\nMust not contain any special characters or symbols\nMust not contain any spaces\nMust not begin with a number")
        usernameFromInput = "User123"

    return usernameFromInput


def greetUser(name):
    # Greet User
    print(f"\nYou are welcome {name}! ")



welcomeUser()
username = usernameInput()
greetUser(username)
