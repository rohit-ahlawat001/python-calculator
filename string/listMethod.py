# getting the first index value of the list

thislist = ["apple", "banana", "cherry"]
print(thislist[0])  # Output: apple

# getting the last index value of the list

llist2 = ["apple", "banana", "cherry"]
print(llist2[-1])  # Output: cherry


addItem1 = ["apple", "banana", "cherry"]
addItem1.append("orange")
print(addItem1)  # Output: ['apple', 'banana', 'cherry', 'orange']

addItem2 = ["apple", "banana", "cherry"]
addItem2.append(["orange", "kiwi"])
print(addItem2)  # Output: ['apple', 'banana', 'cherry', ['orange', 'kiwi']]

addItem2 = ["apple", "banana", "cherry", ["orange", "kiwi"]]

print(addItem2[3])     # ['orange', 'kiwi']
print(addItem2[3][0])  # orange
print(addItem2[3][1])  # kiwi  (In case of nested list, we can access the items by referring to the index number of the nested list followed by the index number of the item inside that nested list.)


# EXTEND METHOD OF LISTING
list3 = [1, 2, 3, 4, 5]
list3.extend([6])
print(list3)  # Output: [1, 2, 3, 4, 5, 6]

# INSERT METHOD OF LISTING
list4 = [1, 2, 3, 4, 5]
list4.insert(2, 10)
print(list4)  # Output: [1, 2, 10, 3]



# Donon ka kaam alag hai, isliye unke arguments ka type bhi alag hota hai:

# append(x) ek single element leta hai aur use list ke end mein 1 item ki tarah jodta hai (chahe x number ho, string ho, ya doosri list).

# extend(iterable) ek iterable (jaise list, tuple, set) leta hai aur uske har element ko unpack karke list ke end mein add karta hai.

# Aapke Code Ka Output
# Python
# lsOne = [1, 2, 3, 4]
# lsOne.extend([1])  # [1] khula -> 1 add hua  => [1, 2, 3, 4, 1]
# lsOne.append(2)    # 2 directly add hua     => [1, 2, 3, 4, 1, 2]
# print(lsOne)       # [1, 2, 3, 4, 1, 2]




# REMOVE METHOD OF LISTING
list5 = [1, 20, 3, 4, 5, 10]
list5.remove(3)
print(list5)  # Output: [1, 20, 4, 5, 10]

list5.pop(1)
print(list5)  # Output: [1, 4, 5, 10]


# While remmoving the items then can not remove the last item of the list because it will give an error. So, we can use pop() method to remove the last item of the list.

# Sort List Alphanumerically
# Sort is case sensitive, with all capital letters being sorted before lower case letters:

thislist = ["orange", "mango", "kiwi", "pineapple", "banana"]
thislist.sort()
print(thislist)

#case insensitive sort
thislist = ["orange", "Mango", "kiwi", "Pineapple", "banana"]
thislist.sort()
print(thislist)  # Output: ['Mango', 'Pineapple', 'banana', 'kiwi', 'orange']

# prining case insensitive sort in lower case
thislist = ["orange", "Mango", "kiwi", "Pineapple", "banana"]
thislist.sort(key=str.lower)    
print(thislist)  # Output: ['banana'    , 'kiwi', 'Mango', 'orange', 'Pineapple']   


#### CASE SENSITIVE 

# Python by default case-sensitive hai — isliye "Python" aur "python" alag-alag maane jaate hain ("Python" == "python" ka result False aata hai). Jab aap case-insensitive comparison ya search karte hain, toh "Python", "python", aur "PYTHON" sabko same treat kiya jaata hai.


# Popular Case-Sensitive Languages
# C / C++

# Java

# Python

# JavaScript / TypeScript

# C#

# Go (Golang)

# Rust

# PHP (variables aur constants case-sensitive hote hain; function/class names mostly case-insensitive)

# Swift

# Kotlin

# Ruby

# Perl


# Quick Contrast: Case-Insensitive Languages (Comparison ke liye)
# SQL (keywords/table names usually case-insensitive; DB/OS ke hisaab se kabhi-kabhi vary kar sakta hai)

# HTML / CSS (tags aur property names)

# VB / VB.NET

# Pascal / Delphi

# Fortran