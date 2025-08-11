# to create an empty list called 'my_list'
my_list = []


# to append the following element 10, 20, 30, 40
my_list.append(10, 20, 30, 40)


print(my_list)


# to insert the value 15 at the second position
my_list.insert(1, 15)

print(my_list)


# to extend my_list with the values 50, 60, 70
my_list.extend([50, 60, 70])

print(my_list)



# to remove the last element from my_list
my_list.pop()

print(my_list)



# to sort my_list in ascending order
my_list.sort()
print(my_list)


# Find and print the index of the value 30 in my_list
index_of_30 = my_list.index(30)
print(f"The index of 30 in my_list is: {index_of_30}")