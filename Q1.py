
#Question 1

"""Sum Only Numbers From Mixed List
Problem Statement
Given a list containing integers, numeric strings, and alphabetic characters, calculate the sum of
valid integers only.
Input:
[1, 2, 3, "4", "a", "b", "c", 5]
Output:
15"""

x=[1, 2, 3, "4", "a", "b", "c", 5]
num=[]


for i in x:
	if type(i)==int:
		num.append(i);
	elif type(i)==str and i.isdigit():
		num.append(int(i));
	

sum=0
for j in num:
	sum+=j

print(sum)
