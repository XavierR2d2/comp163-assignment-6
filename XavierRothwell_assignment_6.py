#printing the title of the code and what it need to be inputed
print("Enter contact information (format:name|phone|email|address)\n")
print("=== CONTACT DIRECTORY ===\n")

contacts = []
while True:
    Contact_input = input("").strip()
    if Contact_input.lower() == "done":
        break
    if not Contact_input:
        continue
    #making each section into their own variable
    sections = Contact_input.split("|")

    name = sections[0]
    phone = sections[1]
    email = sections[2]
    address = sections[3]

