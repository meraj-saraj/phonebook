from contact import Contact
from database_manager import DatabaseManager
from helpers import get_contact_number
from helpers import get_name
from menu import main_menu 
from menu import edit_menu
from menu import search_menu


database = DatabaseManager()

#تابع چاپ پیام موفقیت عملیات
#ورودی: نام عملیات 
#خروجی:چاپ پیام مناسب
def print_done_message(oprate_name):
        print(f"\n***{oprate_name} is done.***")

#تابع هندل عملیات اضافه کردن مخاطب
def handle_save_contact():
    name = get_name()
    while True:
        number = get_contact_number("contact number")
        contact = Contact(name,number)

        is_saved =database.save_contact(contact)
        if is_saved:
            print_done_message("Saved")
            return

        else:
            print("The contact number already exists.")

#تابع هندل کردن حذف مخاطب
def handle_remove():
    while True:
        contact_number = get_contact_number("contact number to remove")
        is_removed = database.remove_contact(contact_number)
        if is_removed:
            print_done_message("Removed")
            return
        else:
            print("The contact not found.")

#تابع هندل ویرایش شماره مخاطب
def handle_edit_number():
    contact_number_to_edit = get_contact_number("contact number")
    new_number = get_contact_number("new contact number")
    edit_staus = database.edit_contact_number(contact_number_to_edit,new_number)
    print(edit_staus)


#تابع هندل ویرایش نام مخاطب
def handle_edit_name():
    contact_number_to_edit= get_contact_number("contact number")
    new_name = get_name()
    edit_status = database.edit_contact_name(contact_number_to_edit,new_name)
    print("\n",edit_status)

#تابع هندل عملیات ویرایش
def handle_edit_item():
        edit_item = edit_menu()
        if edit_item == "1":
            handle_edit_number()

        elif edit_item == "2":
            handle_edit_name()

#تابع هندل جستجو با نام
def handle_search_by_name():
    while True:
        name = get_name()
        found_contacts = database.find_contact_by_name(name)
        if found_contacts:
            for contact in found_contacts:
                print(contact)
            return
        else:
            print("\nContact not found.")

#تابع جستجو با شماره
def handle_search_by_number():
    contact_number = get_contact_number("contact number")

    found_contact = database.find_contact_by_number(contact_number)
    if found_contact:
        print(found_contact)

    else:
        print("\nContact not found.")

#تابع هندل عملیات جستجو
def handle_search():
    while True:
        search_item = search_menu()
        if search_item == "1":
            handle_search_by_name()
            return
        elif search_item == "2":
            handle_search_by_number()
            return
        else:
            print("Invalid request.")

#تابع نمایش همه مخاطبین
def show_all_contacts():
    contacts = database.get_all_contacts()
    if not contacts:
        print("\nContacts not found.")
        return
    for contact in contacts:
        print(contact)


operations = {
    "1":handle_save_contact,
    "2":handle_remove,
    "3":handle_edit_item,
    "4":handle_search,
    "5":show_all_contacts
}
def main():
    print("\n******PhoneBook******")
    while True:
        choice = main_menu()

        if choice == "6":
            print("Exit...")
            return
        
        elif choice not in operations:
            print("\nInvalid request.")
        
        else:
            operations[choice]()


main()