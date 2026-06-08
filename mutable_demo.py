my_list = [10, 20, 30]

print("Before modification:", my_list)

my_list[0] = 100

print("After modification:", my_list)


my_tuple = (1, 2, 3)

print("Before:", my_tuple)
print("ID:", id(my_tuple))

my_tuple = (1, 2, 4)

print("After:", my_tuple)
print("ID:", id(my_tuple))
