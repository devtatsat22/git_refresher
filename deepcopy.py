import copy

# Original 2D list
original = [[1, 2], [3, 4]]

# Shallow copy
shallow = copy.copy(original)

# Deep copy
deep = copy.deepcopy(original)

# Modify an element in the nested list
original[0][0] = 99

print("Original:", original)
print("Shallow Copy:", shallow) #change in original will affect the shallow copy
print("Deep Copy:", deep) #change in original will not affect the deep copy

# modified
