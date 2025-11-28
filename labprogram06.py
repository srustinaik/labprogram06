import sys
print("palindrome checker program")
if len(sys.argv)==2:
    text=sys.argv[1]
else:
    text="madam"
    print("\n argument not provided using default value:")
    print("default string=madam")

    if text.lower()==text[::-1].lower():
        print(f"\n'{text}' is a palindrome")
    else:print(f"\n'{text}'is not a palindrome")
