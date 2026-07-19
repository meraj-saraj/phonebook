class Contact:
    def __init__(self,name,number):
        self.name = name
        self.number = number

    def __str__(self):
        return (
            f"Name : {self.name}\n"
            f"Contact number : {self.number}\n"
        )