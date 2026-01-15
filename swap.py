text = input("Enter a line: ")

if text.isupper():
    print(text.lower())
elif text.islower():
    print(text.upper())
else:
    print(text.swapcase())