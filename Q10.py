# Question 10
"""Find Common Elements Between
Two Lists (Unique)
Problem Statement
Given two lists, return the unique common elements.
Input:
[1, 2, 3, 4]
[3, 4, 4, 5, 6]
Output:
[3, 4]"""

list1=[1,2,3,4]
list2=[3, 4, 4, 5, 6]

seen={}
for i in list1:
	if i not in seen:
		seen[i]=1
	else:
		seen[i]=seen.get(i,0)+1

for j in list2:
	if j not in seen:
		seen[j]=1
	else: 
		seen[j]=seen.get(j,0)+1

for i in seen:
	if seen[i]>1:
		print(i)