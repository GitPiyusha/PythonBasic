#Question 2
"""Count Frequency of Words (Ignore
Case & Symbols)
Problem Statement
Write a program that counts the frequency of each word in a sentence, ignoring punctuation and
case.
Input:
"Hello, hello!! How are you? Are you okay?"
Output:
{'hello': 2, 'how': 1, 'are': 2, 'you': 2, 'okay': 1}"""

import string
y="Hello, hello!! How are you? Are you okay?"
y=y.lower()
for ch in string.punctuation:
	y=y.replace(ch,"")

words= y.split(" ")

freq={}
for wd in words:
	if  wd in freq:
		freq[wd]+=1
	else:
		freq[wd]=1
print(freq)