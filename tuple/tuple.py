
# # Tuple is an ordered collection of fixed data items.
# # We cannot modify the elements of a tuple because it is immutable.

# # Set is an unordered collection of unique items.
# # It cannot contain duplicate elements.


# # Tuple can be created in two ways.

# t = (2,)
# t2 = tuple([2, 5, 6, 3])

# print(type(t))
# print(type(t2))


# # In a tuple, we cannot directly add, delete, or modify individual elements.
# # However, we can add, delete, or modify elements by first converting the tuple into a list.

# li = list(t2)
# li[0] = 520
# li.remove(2)

# t2 = tuple(li)
# print(t2)

#creating a set 
s = set()
s2 = set([5,9,3,6])
print(type(s))
print(type(s2))


#creating a set 
s4  = {8,9,6,3,5,7}
print(s4)


#we can add the new element and delete
s4.add(56)
print(s4)

s4.remove(9) # delete an element .if the element does not exist ,it gives key error
s4.discard(7) # delete an element if it exist .if the element is doesnt exist .no error occured

pop = s4.pop()#delete the element randomly and return the deelted element
print("pop")

print(s4)


# we can perform the such operation on the set union,intersection,difference,symeetric_difference
