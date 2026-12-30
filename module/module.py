from moduleImport import moduleImport, open_calculator
# openYoutube
a = moduleImport()
print(a)

# userQuery = input("Enter a YouTube search, or type 'open youtube': ").strip()

# if not userQuery:
#     print("Please enter a search or 'open youtube'.")
# elif not openYoutube(userQuery):
#     print("Could not open YouTube. Check that a browser is available.")


user_calc = input("Enter a calculation (e.g. 12 * 5 + 3): ").strip()

if not user_calc:
    print("Please enter a calculation.")
else:
    print("Answer:", open_calculator(user_calc))