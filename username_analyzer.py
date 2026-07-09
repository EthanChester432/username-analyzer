# Have user enter name
while True:
    print('-' * 32)
    print('       USERNAME ANALYZER')
    print('-' * 32)
    print()
    user_name = input("Please enter your username: ")
# Print statements for username
    print("First letter of your username: ", user_name[0])
    print("Last letter of your username: ", user_name[-1])
# If statement used to check if user_name is over 3 characters if applicable
    if len(user_name) >= 3:
        print("First three letters of username: ", user_name[0:3])
    else:
        print('First three letters are NOT applicable')
    print("Username backwards: ", user_name[::-1])
    print('Username length: ', len(user_name))
# if statement to check for vowel
    if user_name[0].lower() in ('a','e','i','o','u'):
        print("Username starts with vowel")
    else:
        print("Username does not start with vowel")
# If statement to check if last character is digit
    if user_name[-1].isdigit():
        print("Username ends with digit")
    else:
        print('Does not end with digit')
    if 'x' in user_name.lower():
        print("Username contains x.")
    else:
        print("Username does not contain x.")
# If username is over or equal to 5 characters long
    if len(user_name) >= 5:
        print("Username is at least 5 characters long")
    else:
        print("Username not long enough")
    print()
    again = input("Do you want to continue (yes/no)? ")
    if again.lower() != 'yes':
        print("Thanks for using the Username Analyzer!")
        break

