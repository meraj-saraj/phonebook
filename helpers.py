def get_contact_number():
    while True:
        number = input("Please enter contact number: ").strip()

        if len(number) != 11 :
            print("The entered number must be 11 digits long.")
        elif not number.isdigit():
            print("The contact number must contain only digits.")
        elif not number.startswith("09"):
            print("The contact number must start with '09'.")
        else:
            return number
        
def get_name():
    while True:
        name = input("Please enter contact name: ").strip().title()
        if len(name) < 3 :
            print("Invalid name.\nThe name must have 3 or more characters.\n")
        else:
            return name