# Write a program to return - 1. zipped list from two lists 2. 
# elements of two lists zipped together, but 2nd list in reverse order 3. 
# elements of two lists zipped into a dictionary

list1 = [1, 2, 3 ,4 ,5]
list2 = [6, 7, 8, 9, 10]

s = zip(list1, list2)
print(list(s))

list2.reverse()

t = zip(list1, list2)
print(list(t))

w = zip(list1, list2)
print(dict(w))