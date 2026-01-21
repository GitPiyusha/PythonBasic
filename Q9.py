#Question 9
""" Convert Nested List into a Flat List
Problem Statement
Flatten a list containing nested lists into a single list.
Input:
[1, [2, 3], [4, [5, 6]], 7]
Output:
[1, 2, 3, 4, 5, 6, 7]"""

y=[1, [2, 3], [4, [5, 6]], 7]
 

def flat(lis):
    res=[]
    for i in lis:
        if isinstance(i,list):
            res=res+flat(i)
        else:
            res.append(i)
    return res
            

print(flat(y))
	