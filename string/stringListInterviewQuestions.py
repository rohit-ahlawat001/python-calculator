print("File Workings")

# Given nums = [4, 2, 4, 1, 2, 5], remove duplicates in place while keeping first-seen order (explain why naive for x in nums: nums.remove(x) is a bug).


# LIST OF THE QUESTION FO THE REAL BASE USE IN THE PROJECT FOR THE STRING AND THE LIST

# String Methods (Everyday Tasks)
# Login Email Check
# Given email = "  User@Example.COM  ", clean spaces and lowercase it so it matches a database record (strip(), lower()).


# Filename Extension Check
# Given filename = "report_final.PDF", check if it ends with ".pdf" after normalizing case (endswith()).


# Name Formatting
# Given full_name = "aarav sharma", convert it to "Aarav Sharma" (title()).


# Price Tag Cleanup
# Given price = "$499.00", remove the leading "$" and split the rupees/dollars part from the paise/cents part (removeprefix(), split(".")).


# Word Masking
# Given message = "My OTP is 482910", replace "482910" with "******" (replace()).


# CSV Tag Builder
# Given tags = ["python", "beginner", "notes"], turn them into one string "python, beginner, notes" (join()).


# List Methods (Everyday Tasks)


# Shopping Cart Add
# Start with cart = ["milk", "eggs"], add "bread" to the end (append()), then add ["butter", "jam"] from a second list (extend()).


# Pinned Reminder
# Start with tasks = ["check email", "standup"], put "fix login bug" at position 0 (insert()).


# Remove Out-of-Stock Item
# Given items = ["pen", "notebook", "marker", "pen"], remove the first "pen" (remove()).


# Undo Last Action
# Given history = ["open", "type", "bold"], remove and return "bold" (pop()).


# Count Votes
# Given votes = ["yes", "no", "yes", "yes"], count how many "yes" votes there are (count()).


# Alphabetical Contact List
# Given names = ["Zoya", "arjun", "Meera"], sort them in place after normalizing case (sort(key=str.lower)).


# Clear Drafts
# Given drafts = ["d1", "d2"], empty the list in place so any other variable pointing to it also sees [] (clear()).

# def unique(nums):
#     seen = set()
#     write = 0

#     for x in nums:
#         if x not in seen:
#             seen.add(x)
#             nums[write] = x
#             write += 1

#     del nums[write:]  # cut off the leftover tail

# nums = [4, 2, 4, 1, 2, 5]
# unique(nums)
# print(nums)  # [4, 2, 1, 5]


#### STRING QUESTIONS

# Login Email Check
# Given email = "  User@Example.COM  ", clean spaces and lowercase it so it matches a database record (strip(), lower()).

# def cleanEmail(email: str):
#     return email.strip().lower()

# exampleEmail = "rohit.admtechnologies@gmail.com"
# inputEmail = input("Enter the Email: " )
# cleanedEmail = cleanEmail(inputEmail)
# print(cleanedEmail)

# if cleanedEmail == exampleEmail:
#     print("Email Matched")
# else:
#     print("Email Not Matched")



# Filename Extension Check
# Given filename = "report_final.PDF", check if it ends with ".pdf" after normalizing case (endswith()).

# Word Masking
# Given message = "My OTP is 482910", replace "482910" with "******" (replace()).

# otp = input("Enter your otp: ")
# maskedinput = otp.replace(otp, "*" * len(otp))
# print(f"YOur otp is", {maskedinput})

# otp = input("Enter your otp: ")
# maskedinput = "*" * len(otp)
# print(f"YOur otp is", {maskedinput})


#### LIST METHODS QUESTIONS ANWERS 

# Start with cart = ["milk", "eggs"], add "bread" to the end (append()), then add ["butter", "jam"] from a second list (extend()).

# cart = ["milk", "eggs"]
# print(cart)
# cart.append("bread")
# print(cart)

### Extend List Using the Extend Method use the data adding inside the list 

# cart =["milk", "eggs", "bread"]
# cart.extend(["Butter", "Jam"])
# print(cart)


### Append using the append method inside the nexted listing

# cart = ["milk", "eggs", "bread"]
# cart.append(["butter", "jam"])
# print(cart)

# cart = [1,2,3,4,5]
# cart.append([6,7])
# print(cart[5][1])
# # print(cart)


### Insert me data Index pe add hota hai or data extend hota hai same index pr or index ki value increase o jati h

# numList=[1,3,4,2,4]
# numList.insert(4,5)
# numList.insert(4,6)
# print(numList)

# Pinned Reminder
# Start with tasks = ["check email", "standup"], put "fix login bug" at position 0 (insert()).

# tasks = ["check email", "standup"]
# tasks.insert(0, "fix login bug")
# print(tasks)


# Remove Out-of-Stock Item
# Given items = ["pen", "notebook", "marker", "pen"], remove the first "pen" (remove()).

# items = ["pen", "notebook", "marker", "pen"]
# out_of_stock = "pen"

# if out_of_stock in items:
#     items.remove(out_of_stock)
# print(items)

# items = ["pen", "notebook", "marker", "pen"]
# items.remove("pen")
# print(items)

# Count Votes
# Given votes = ["yes", "no", "yes", "yes"], count how many "yes" votes there are (count()).

# votes = ["yes", "no", "yes", "yes"]
# yesVotes = votes.count("yes")
# print(yesVotes)

### TUPLE IS THE IMUTABLE AND THE UNCHANGABLE BUT IF WE NEED TO UPDATE THE VALUE IN THE TUPLE THEN WE NEEDTO CHANGE THE TUPLE INTO THE LIST AND THE MAKE IT TUPLE AGAIN 

### THAT'S WHY WE UPDATE THE VALUE INTO THE TUPLE

# tpple = ("apple", "banana", "cherry")
# print(tpple)
# print(type(tpple))
# newList =list(tpple)
# print(type(newList))
# newList.append("Mango")
# tpple = tuple(newList)
# print(type(tpple))
# print(tpple)

# It's called type conversion (or type casting): you convert the tuple to a list, modify it, and convert it back. It's the standard workaround for tuples being immutable. It creates a new tuple rather than changing the original one.

# Unpacking a Tuple
# When we create a tuple, we normally assign values to it. This is called "packing" a tuple:

# fruits = ("apple", "banana", "cherry")

# (green, yellow, red) = fruits

# print(green)
# print(yellow)
# print(red)

### Values are assigned to the Green, Yellow & Red

############