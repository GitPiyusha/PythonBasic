
#Question 3
"""Remove Duplicates While Preserving
Order
Problem Statement
Remove duplicate elements from a list without changing the original order.
Input:
[5, 3, 5, 2, 3, 1, 2]
Output:
[5, 3, 2, 1]"""

x=[5, 3, 5, 2, 3, 1, 2]
new=[]

for i in x:
	if i not in new:
		new.append(i)

print(new)