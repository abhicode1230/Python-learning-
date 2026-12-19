word1 = input("Enter first word: ").lower().replace(" ", "")
word2 = input("Enter second word: ").lower().replace(" ", "")

if sorted(word1) == sorted(word2):
    print("Yes! Both words are Anagrams.")
else:
    print("No! They are NOT Anagrams.")