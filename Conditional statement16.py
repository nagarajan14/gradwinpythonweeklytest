ch = input("Enter a character: ")
th=ch.lower()
if th in ['a', 'e', 'i', 'o', 'u']:
    print("Vowel")
elif th.isalpha():
    print("Consonant")
else:
    print("Not an alphabet character")
