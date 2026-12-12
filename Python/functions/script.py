# Lesson introduced the .remove method for lists and the concept of bare returns to break out of a function early when needed.

# contacts = ["Freda", "Homer", "Chance"]

# Removes item from list
# contacts.remove("Homer")

# print(contacts) # ["Freda", "Chance"]

# contacts = ["Freda", "Homer", "Chance"]

# Will throw an error since item cannot be found in the list
# contacts.remove("Latisha's mom!!! Latisha's mom!!!")

# print(contacts) # ["Freda", "Chance"]

# contacts = ["Freda", "Homer", "Chance"]

# def remove_contacts(contacts, name):
#   for contact in contacts:
#     if contact == name:
#       contacts.remove(contact)
#       print(f"Removed {name}.")
#      # Bare return.... we have seen this a million times   
#       return
#   print(f"{name} isn't in your contacts.")

# remove_contacts(contacts, "Homer")