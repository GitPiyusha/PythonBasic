#Question 8
"""Find Numbers That Appear More
Than Once
Problem Statement
Given a list of integers, return numbers that occur more than once.
Input:
[1, 2, 3, 2, 4, 5, 1, 1]
Output:
[1, 2]"""

y=[1, 2, 3, 2, 4, 5, 1, 1]
freq={}
for i in y:
	 freq[i] = freq.get(i, 0) + 1

new=[]
for i in freq:
	if freq[i]>1:
		new.append(i)

print(new)