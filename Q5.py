#Question 5
""" Extract Only Digits From a String
Problem Statement
Extract all digits from a string and form a new integer.
Input:
"a1b2c3d4e"
Output:
1234"""

y="a1b2c3d4e"
x=list(y)
new=[]
print(x)
for i in y:
	if i.isdigit():
		new.append(int(i))

digit=0
for d in new:
	digit=digit*10+d

print(digit)