from moduleImport import moduleImport, openYoutube

a = moduleImport()
print(a)

userQuery = input("Enter a YouTube search, or type 'open youtube': ").strip()

if not userQuery:
    print("Please enter a search or 'open youtube'.")
elif not openYoutube(userQuery):
    print("Could not open YouTube. Check that a browser is available.")

