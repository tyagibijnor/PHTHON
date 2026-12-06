## Phone Book App
class PhoneBook:

    contact = []

    def __init__(self, name, number):
        self.name = name
        self.number = number
        PhoneBook.contact.append(self)

    def show_contact(self):
        print(f"{self.name} : {self.number}")

    @classmethod
    def show_all_contact(cls):
        if len(cls.contact) == 0:
            print(f"No contacts in phone book")
        else:
            for con in cls.contact:
                con.show_contact()


con1 = PhoneBook("Navneet", 12365458545)
con2 = PhoneBook("Sam", 8578548548)

con1.show_contact()
con2.show_contact()

print(f"All Contact")
con1.show_all_contact()
