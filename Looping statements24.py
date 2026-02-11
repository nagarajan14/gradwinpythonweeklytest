text = input("Enter a string: ").lower()
count = 0

for ch in text:
    if ch in ['a', 'e', 'i', 'o', 'u']:
        count += 1

print("Number of vowels:", count)
