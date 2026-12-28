# Set
# Sets are used to store multiple items in a single variable.

# Set is one of 4 built-in data types in Python used to store collections of data, the other 3 are List, Tuple, and Dictionary, all with different qualities and usage.

# A set is a collection which is unordered, unchangeable*, and unindexed.

# * Note: Set items are unchangeable, but you can remove items and add new items.


# 1. Unordered (Koi fixed order nahi)
# Set mein items kisi position/sequence mein store nahi hote. Elements unke hash values ke hisaab se buckets mein jaate hain.

# Isliye print() karne par order har baar ya naye elements add/remove karne ke baad badal sakta hai.

# Equality check mein order matter nahi karta:

# Python
# {1, 2, 3} == {3, 1, 2}  # True
# 2. Unchangeable* (Existing items ko in-place edit nahi kar sakte)
# Aap set ke andar baithe kisi specific element ko replace/modify nahi kar sakte (jaise list mein lst[0] = 99).

# * (star) ka matlab: Set khud mutable hai—aap naye items add (.add(), .update()) aur purane items remove (.remove(), .discard(), .pop()) kar sakte hain.

# Agar aapko set ko bilkul freeze/immutable karna hai, toh frozenset use hota hai.

# 3. Unindexed (Index se access ya slice nahi kar sakte)
# Set mein 0, 1, 2 jaise indices exist nahi karte.

# Direct indexing aur slicing error deti hai:

# Python
# s = {"apple", "banana", "mango"}
# # s[0]     -> TypeError: 'set' object is not subscriptable
# # s[0:2]   -> TypeError: 'set' object is not subscriptable




# Sets are written with curly brackets.

# ExampleGet your own Python Server
# Create a Set:

# thisset = {"apple", "banana", "cherry"}
# print(thisset)


# Unordered
# Unordered means that the items in a set do not have a defined order.

# Set items can appear in a different order every time you use them, and cannot be referred to by index or key.

# Unchangeable
# Set items are unchangeable, meaning that we cannot change the items after the set has been created.

# Once a set is created, you cannot change its items, but you can remove items and add new items.

# Duplicates Not Allowed
# Sets cannot have two items with the same value.

# Example
# Duplicate values will be ignored:

# thisset = {"apple", "banana", "cherry", "apple"}

# print(thisset)


# Get the Length of a Set
# To determine how many items a set has, use the len() function.

# Example
# Get the number of items in a set:

# thisset = {"apple", "banana", "cherry"}

# print(len(thisset))



# Access Items
# You cannot access items in a set by referring to an index or a key.

# But you can loop through the set items using a for loop, or ask if a specified value is present in a set, by using the in keyword.

# ExampleGet your own Python Server
# Loop through the set, and print the values:

# thisset = {"apple", "banana", "cherry"}

# for x in thisset:
#   print(x)


#   Add Items
# Once a set is created, you cannot change its items, but you can add new items.

# To add one item to a set use the add() method.

# ExampleGet your own Python Server
# Add an item to a set, using the add() method:

# thisset = {"apple", "banana", "cherry"}

# thisset.add("orange")

# print(thisset)


# Add Sets
# To add items from another set into the current set, use the update() method.

# Example
# Add elements from tropical into thisset:

# thisset = {"apple", "banana", "cherry"}
# tropical = {"pineapple", "mango", "papaya"}

# thisset.update(tropical)

# print(thisset)



# Remove Item
# To remove an item in a set, use the remove(), or the discard() method.

# ExampleGet your own Python Server
# Remove "banana" by using the remove() method:

# thisset = {"apple", "banana", "cherry"}

# thisset.remove("banana")

# print(thisset)


# Loop Items
# You can loop through the set items by using a for loop:

# ExampleGet your own Python Server
# Loop through the set, and print the values:

# thisset = {"apple", "banana", "cherry"}

# for x in thisset:
#   print(x)



# Join Sets
# There are several ways to join two or more sets in Python.

# The union() and update() methods joins all items from both sets.

# The intersection() method keeps ONLY the duplicates.

# The difference() method keeps the items from the first set that are not in the other set(s).

# The symmetric_difference() method keeps all items EXCEPT the duplicates.

# Union
# The union() method returns a new set with all items from both sets.

# ExampleGet your own Python Server
# Join set1 and set2 into a new set:

# set1 = {"a", "b", "c"}
# set2 = {1, 2, 3}

# set3 = set1.union(set2)
# print(set3)


# Join Multiple Sets
# All the joining methods and operators can be used to join multiple sets.

# When using a method, just add more sets in the parentheses, separated by commas:

# Example
# Join multiple sets with the union() method:

# set1 = {"a", "b", "c"}
# set2 = {1, 2, 3}
# set3 = {"John", "Elena"}
# set4 = {"apple", "bananas", "cherry"}

# myset = set1.union(set2, set3, set4)
# print(myset)



# Join a Set and a Tuple
# The union() method allows you to join a set with other data types, like lists or tuples.

# The result will be a set.

# Example
# Join a set with a tuple:

# x = {"a", "b", "c"}
# y = (1, 2, 3)

# z = x.union(y)
# print(z)



# Intersection
# Keep ONLY the duplicates

# The intersection() method will return a new set, that only contains the items that are present in both sets.

# Example
# Join set1 and set2, but keep only the duplicates:

# set1 = {"apple", "banana", "cherry"}
# set2 = {"google", "microsoft", "apple"}

# set3 = set1.intersection(set2)
# print(set3)


# Python frozenset
# frozenset is an immutable version of a set.

# Like sets, it contains unique, unordered, unchangeable elements.

# Unlike sets, elements cannot be added or removed from a frozenset.

# Creating a frozenset
# Use the frozenset() constructor to create a frozenset from any iterable.

# ExampleGet your own Python Server
# Create a frozenset and check its type:

# x = frozenset({"apple", "banana", "cherry"})
# print(x)
# print(type(x))




# Method	Shortcut	Description	Try it
# copy()	 	Returns a shallow copy	
# difference()	-	Returns a new frozenset with the difference	
# intersection()	&	Returns a new frozenset with the intersection	
# isdisjoint()	 	Returns True if there is NO intersection between two frozensets	
# issubset()	<= / <	Returns True if this frozenset is a (proper) subset of another	
# issuperset()	>= / >	Returns True if this frozenset is a (proper) superset of another	
# symmetric_difference()	^	Returns a new frozenset with the symmetric differences	
# union()	|	Returns a new frozenset containing the union


# Set Methods
# Python has a set of built-in methods that you can use on sets.

# Method	Shortcut	Description
# add()	 	Adds an element to the set
# clear()	 	Removes all the elements from the set
# copy()	 	Returns a copy of the set
# difference()	-	Returns a set containing the difference between two or more sets
# difference_update()	-=	Removes the items in this set that are also included in another, specified set
# discard()	 	Remove the specified item
# intersection()	&	Returns a set, that is the intersection of two other sets
# intersection_update()	&=	Removes the items in this set that are not present in other, specified set(s)
# isdisjoint()	 	Returns True if NO items of this set is present in another set
# issubset()	<=	Returns True if all items of this set is present in another set
#  	<	Returns True if all items of this set is present in another, larger set
# issuperset()	>=	Returns True if all items of another set is present in this set
#  	>	Returns True if all items of another, smaller set is present in this set
# pop()	 	Removes an element from the set
# remove()	 	Removes the specified element
# symmetric_difference()	^	Returns a set with the symmetric differences of two sets
# symmetric_difference_update()	^=	Inserts the symmetric differences from this set and another
# union()	|	Return a set containing the union of sets
# update()	|=	Update the set with the union of this set and others