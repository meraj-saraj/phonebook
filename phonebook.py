class PhoneBook:
    def __init__(self):
        self.contacts =[]


#تابع جستجو بر اساس شماره مخاطب
#ورودی:شماره مخاطب
#خروجی:در صورت وجود شماره شی مخاطب
#در غیر این صورت ناون
    def find_contact_by_number(self,contact_number):
        for contact in self.contacts:
            if contact.number == contact_number :
                return contact
        return None

#تابع جستجو بر اساس نام
#ورودی:نام مخاطب
#خروجی:لیستی از مخاطبین با نام مشابه
    def find_contact_by_name(self,contact_name):
        found_contacts = []
        for contact in self.contacts:
            if contact.name == contact_name :
                found_contacts.append(contact)
        return found_contacts
    
#تابع ذخیره مخاطب 
#ورودی:شی مخاطب
#خروجی:در صورت ذخیره شدن درست
#و در غیر این صورت اشتباه
    def save_contact(self,contact):
        found_contact = self.find_contact_by_number(contact.number)

        if not found_contact:
            self.contacts.append(contact)
            return True

        return False
    
#تابع حذف مخاطب
#ورودی:شماره مخاطب
#خروجی:درصورت حذف شدن درست 
#و در غیر این صورت اشتباه
    def remove_contact(self,contact_number):
        found_contact = self.find_contact_by_number(contact_number)

        if found_contact:
            self.contacts.remove(found_contact)
            return True

        return False
        
#تابع ویرایش شماره مخاطب
#ورودی:شماره فعلی مخاطب و شماره جدید
#خروجی:در صورت تغییر شماره درست
#در غیر این صورت اشتباه
    def edit_contact_number(self,contact_number,new_number) :
        if contact_number != new_number:
            existing_contact = self.find_contact_by_number(new_number)

            if not existing_contact:
                contact_to_edit = self.find_contact_by_number(contact_number)

                if contact_to_edit:
                    contact_to_edit.number = new_number
                    return "Edit successful"
                else:
                    return "Current contact not found"
            else:
                return "New number already exists"
        return "The new number is the same as the current number."
        

#تابع ویرایش نام مخاطب
#ورودی:شماره مخاطب و نام جدید
#خروجی:در صورت تغییر نام درست
#درغیر این صورت اشتباه
    def edit_contact_name(self,contact_number,new_name):
        contact_to_edit = self.find_contact_by_number(contact_number)
        if contact_to_edit:
            contact_to_edit.name = new_name
            return "Edit successful"
        return "Current contact not found"
        