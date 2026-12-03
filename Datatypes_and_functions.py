# #Tuple
# cities = ("Mumbai", "Delhi", "Bengaluru", "Chennai", "Kolkata", "Mumbai")

# print("Tuple:", cities)

# #Count
# print("Count of Mumbai:", cities.count("Mumbai"))

# #Index
# print("Index of Chennai:", cities.index("Chennai"))

# # Length
# print("Length:", len(cities))

# # Membership
# print("Delhi in tuple?", "Delhi" in cities)

# # Min & Max (alphabetical)
# print("Min:", min(cities)) 
# print("Max:", max(cities))

# # DICTIONARY
# capitals = {
# "Maharashtra": "Mumbai",
# "Kerela": "Thiruvananthapuram",
# "Tamil Nadu": "Chennai",
# "Gujarat": "Gandhinagar"
# }

# print("Dictionary:", capitals)

# # Get & Access
# print("Capital of Kerala:", capitals.get("Kerala"))

# # Keys, Values, Items
# print("States:", capitals.keys())
# print("Capitals:", capitals.values())
# print("Pairs:", capitals.items ())

# # Update & Add
# capitals.update({"Karnataka": "Bengaluru"})
# capitals["Punjab"] = "Chandigarh"
# print("After Update:", capitals)

# # Remove
# capitals.pop("Tamil Nadu")    # remove by key
# capitals.popitem()            # remove last inserted
# print("After Pop & Popitem:", capitals)

# # Copy & Clear
# copy_caps = capitals.copy()
# capitals.clear()
# print("Copied:",copy_caps)
# print("cleared:", capitals)

# # SET
# languages = {"Hindi","English","Marathi","Tamil","Telugu"}

# print("Original Set:", languages)

# # Add & Remove

# languages.add("Gujratri")
# languages.discard("English")
# print("After Add & Discard:", languages)

# # Remove (Error if not present)
# languages.remove("Hindi")

# # Set Operations
# south = {"Tamil","Telugu","Kannada"}
# print("Union:", languages.union(south))
# print("Intersection:", languages.intersection(south))
# print("Difference:", languages.difference(south))
# print("Symmetric Difference:", languages.symmetric_difference(south))

# #Copy & Clear
# copy_lang = languages.copy()
# languages.clear()
# print("Copied:", copy_lang)
# print("Cleared:", languages)
