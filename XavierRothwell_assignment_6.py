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

 #Making Sure the beginning of each part of the name is Capital
    name_section = name.strip().split()
    for i in range(len(name_section)):
        name_section[i] = name_section[i].title()
    name = " ".join(name_section)
    
  #Formatting Phone as (XXX) XXX-XXXX
    numbers = ""
    for j in phone:
        if j.isdigit():
            numbers += j
    if len(numbers) == 10:
        phone = f"({numbers[:3]}) {numbers[3:6]}-{numbers[6:]}"
    else:
        phone = phone.strip()

    #making the email lowercase and stripping the extra space
    email = email.strip().lower()

    #Properly capitalizating everything and making the state abbreviations all Uppercase
    address = address.replace(",", "")
    address_streetname = address.strip().split()
    for i in range(len(address_streetname)):
        if len(address_streetname[i]) == 2 and address_streetname[i].isalpha():
            address_streetname[i] = address_streetname[i].upper()
        else:
            address_streetname[i] = address_streetname[i].title()
    address = " ".join(address_streetname)

    contacts.append((name, phone, email, address))

#Printing the outputs of the code
m = 1
for contact in contacts:
    name, phone, email, address = contact
    print(f"CONTACT {m}:")
    print(f"Name:     {name}")
    print(f"Phone:    {phone}")
    print(f"Email:    {email}")
    print(f"Address:  {address}\n")
    m += 1
    
#Print how many inputed contacts were made
print("=== DIRECTORY SUMMARY ===")
print(f"Total contacts processed: {len(contacts)}\n")

#Print the format used when printing
print("=== FORMATTED FOR PRINTING ===")
for name, phone, email, address in contacts:
    name_section = name.strip().split()
    last_name = name_section[-1]
    first_and_middle_name = " ".join(name_section[:-1])
    formatted_name = f"{last_name}, {first_and_middle_name}"
    print(f"{formatted_name:<30} {phone:<20} {email}")


