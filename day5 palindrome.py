word = input("Enter a word to check if it is a palindrome: ")
clean_word = word.lower()

if clean_word == clean_word[::-1]:
    print(f"{word} is a palindrome.")
else:
    print(f"{word} is not a palindrome.")