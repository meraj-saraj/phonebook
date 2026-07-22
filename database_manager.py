import sqlite3
from contact import Contact

class DatabaseManager:
    def __init__(self):
        self.connection = sqlite3.connect("phonebook.db")
        self.cursor = self.connection.cursor()
        self.create_contacts_table()

#تابع گرفتن همه مخاطبین
#خروجی:لیستی از همه مخاطبین
    def get_all_contacts(self):
        contacts = []
        self.cursor.execute("SELECT name,number FROM contacts")

        rows = self.cursor.fetchall()

        for row in rows:
            contact = Contact(row[0],row[1])
            contacts.append(contact)

        return contacts

#تابع ایجاد جدول در دیتابیس
    def create_contacts_table(self):
        self.cursor.execute('''CREATE TABLE IF NOT EXISTS contacts(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        number TEXT NOT NULL UNIQUE);
        ''')
        self.connection.commit()

#تابع بستن اتصال دیتابیس
    def close(self):
        self.connection.close()


#تابع اضافه کردن مخاطب به دیتابیس
#ورودی:شی مخاطب
#خروجی:پیام مناسب 
    def save_contact(self,contact):
        try:
            self.cursor.execute('''INSERT INTO contacts(name,number)VALUES(?,?)''',(contact.name,contact.number))
            self.connection.commit()
            return "save contact successful"
        
        except sqlite3.IntegrityError:
            return "Error : contact number already exists."

#تابع پیدا کردن مخاطب با شماره
#ورودی:شماره مورد نظر
#خروجی:درصورت وجود شماره یک شی مخاطب
#در غیر این صورت ناون
    def find_contact_by_number(self,contact_number):
        self.cursor.execute('''SELECT name,number FROM contacts WHERE number = ?''',(contact_number,))

        row = self.cursor.fetchone()
        if row is None:
            return None
        
        return Contact(row[0],row[1])


#تابع پیدا کردن مخاطب با نام
#ورودی:نام مخاطب
#خروجی:لیستی از مخاطبین با نام مشابه ورودی
    def find_contact_by_name(self,contact_name):
        found_contacts =[]

        self.cursor.execute('''SELECT name,number FROM contacts WHERE name = ?''',(contact_name,))
        rows = self.cursor.fetchall()

        for row in rows:
            contact = Contact(row[0],row[1])
            found_contacts.append(contact)

        return found_contacts
    

#تابع حذف مخاطب
#ورودی:شماره مخاطب مورد نظر
#خروجی:پیام مخاطب پیدا نشد درصورت عدم وجود مخاطب 
#و پیام حذف با موفقیت انجام شد در صورت حذف مخاطب
    def remove_contact(self,contact_number):
            self.cursor.execute('''DELETE FROM contacts WHERE number = ?''',(contact_number,))

            if self.cursor.rowcount == 0 :
                return "Contact not found."

            self.connection.commit()
            return "delete contact successful."


#تابع ویرایش نام مخاطب 
#ورودی:شماره مخاطب مورد نظر و نام جدید
#خروجی:درصورت نبود و یا انجام عملیات پیام مناسب
    def edit_contact_name(self,contact_number,new_name):

        self.cursor.execute('''UPDATE contacts SET name = ? WHERE number = ?''',(new_name,contact_number))

        if self.cursor.rowcount == 0:
            return "Contact not found"
        
        self.connection.commit()
        return "edit contact successful."

#تابع ویرایش شماره مخاطب
#ورودی:شماره مخاطب و شماره جدید مخاطب
#خروجی:پیام مناسب در حالت های مختلف
    def edit_contact_number(self,contact_number,new_number):
        if contact_number == new_number:
            return "The new number is the same as the current number."
        try:
            self.cursor.execute('''UPDATE contacts SET number = ? WHERE number = ?''',(new_number,contact_number))

            if self.cursor.rowcount == 0 :
                return "Contact not found."
                
            self.connection.commit()
            return "Edit successful."
            
        except sqlite3.IntegrityError:
            return "Error : New number already exists."
