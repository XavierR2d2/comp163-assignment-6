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


