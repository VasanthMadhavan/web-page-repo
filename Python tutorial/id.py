check_string = input("Enter a string:")

rev = len(check_string) - 1

for i in check_string:
    if i != check_string[rev]:
        print("Not a Palindrome")
        break
    rev -= 1
if rev == -1:
    print("Palindrome")
