"""
Loop: while loop
contacts = {
"Adam": {"Phone Number": 08019557155, "Email":"bola2@gmail.com"},
"Eve": {"Phone Number": 09167542389, "Email": ola78@gmail.com"}
}


contacts = {}

Menus:
1 Add contact
2 View contact
"""

while True:
    choice = input("Menu Type:\n1 - Add contact\n2 - View\n3 - search contact\n4 - Delete\n5 - Exit\n:")

    if choice == "1":
        print("Add Menu Choice")
    elif choice == "2":
        print("View Menu Choice")
    elif choice == "3":
        print("Search Menu Choice")
    elif choice == "4":
        print("Delete Menu Choice")
    elif choice == "5":
        break
    else:
        print("Invalid Menu Choice! Please select a valid menu!!")