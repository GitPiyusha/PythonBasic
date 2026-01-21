
#Question 7
"""Find All Palindromes in a List

Problem Statement
From a list of strings, return only those which are palindromes.
Input:
["madam", "cat", "level", "python", "racecar"]
Output:
["madam", "level", "racecar"]"""

x=["madam", "cat", "level", "python", "racecar"]
new=[]
for ch in x:
	if ch==ch[::-1]:
		new.append(ch)


print(new)
