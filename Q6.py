
#Question 6
"""Check if Two Strings Are Anagrams
Problem Statement
Check whether two strings are anagrams of each other (ignore case and spaces).
Input:
"Listen", "Silent"
Output:
True"""
a=str(input("Enter word1:"))
b=str(input("Enter word2:"))

a=a.lower()
b=b.lower()

if sorted(a)==sorted(b):
	print(" Is anagram")
else:
	print("not anagram")