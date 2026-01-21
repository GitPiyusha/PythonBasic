#Question 4
"""�. Find the Second Largest Unique
Number
Problem Statement
Given a list of integers, find the 2nd largest unique number.
Input:
[10, 20, 20, 4, 45, 45, 99]
Output:
45"""
x=[10, 20, 20, 4, 45, 45, 99]
x=list(set(x))
x.sort()

print(x[-2])