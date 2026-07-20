def main_menu():
    print("\n1.Add contact\n2.Delete contact\n3.Edit contact\n4.Search contact\n5.All contacts\n6.Exit\n")
    choice = input("Enter your request number: ")

    return choice

def edit_menu():
    print("\n1.Contact number\n2.Contact name\n")
    choice = input("choos edit option: ")
    
    return choice

def search_menu():
    print("\n1.Name\n2.Number")
    choice = input("Search by : ")

    return choice 