set = {8,9,6,3,66,36,36,89}
set2 = {8,9,3,1,4,5,8,6}

#Union is an operation that combines all the elements of two sets into a single set. It removes duplicate elements.
union = set.union(set2)
print("union: ",union)

#Intersection is an operation that returns only the common elements present in both sets.
intersection = set.intersection(set2)
print("intersection: ",intersection)

#Difference is an operation that returns the elements that are present in the first set but not in the second set.
difference = set.difference(set2)
print("difference:" ,difference)

#Symmetric difference is an operation that returns all elements that are present in either of the two sets but not in both sets. It removes common elements.
# It returns the elements that are present in either set but not in both sets.
# It removes the common elements.
symmetricdifference = set.symmetric_difference(set2)
print("sdiffernce:", symmetricdifference)
