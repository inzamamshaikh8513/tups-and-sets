my_set = {1, 2, 3, 3, 4, 5, 5, 5}
print("og set: ", my_set)

my_set.add(7)
print("updated set: ", my_set)

set1 = my_set
set2 = (2, 4, 6)

print(set1)
print(set2)
print("union")
print(set1.union(set2))
print("intersect")
print(set1.intersection(set2))