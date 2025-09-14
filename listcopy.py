# Demonstrate assignment vs copy in Python lists

# Original list
a = [1, 2, 3]

# Assigning 'a' to 'b' does NOT create a new list, both refer to the same object
b = a

# Creating a separate (shallow) copy of 'a'
c = a.copy()

# Print memory addresses (ids) to show which variables refer to the same object
print("id(a):", id(a))
print("id(b):", id(b))  # Same as id(a)
print("id(c):", id(c))  # Different from id(a) and id(b)

# Modify 'a' and see the effect on 'b' and 'c'
a.append(4)
print("After appending 4 to a:")
print("a:", a)  # [1, 2, 3, 4]
print("b:", b)  # [1, 2, 3, 4] (b changes because it refers to the same list as a)
print("c:", c)  # [1, 2, 3] (c does not change, it's a separate copy)