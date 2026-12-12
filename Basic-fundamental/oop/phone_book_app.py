## Phone Book App
class PhoneBook:

    contact = []

    def __init__(self, name, number):
        self.name = name
        self.number = number
        PhoneBook.contact.append(self)

    @staticmethod
    def validate_phone_number(number):
        if len(number) >= 8 and number.isdigit():
            return True
        else:
            return False


    @classmethod
    def add_contact(cls):
        """Add one or more contacts using interactive input."""
        try:
            total_contacts = int(input("How many contacts do you want to add? "))
        except ValueError:
            print("Invalid input. Please enter a whole number.")
            return

        if total_contacts <= 0:
            print("Please enter a number greater than zero.")
            return

        for _ in range(total_contacts):
            contact_name = input("Please enter contact name: ").strip()
            phone_number = input("Please enter phone number: ").strip()

            if not contact_name:
                print("Contact name cannot be empty. Contact skipped.")
                continue

            if not cls.validate_phone_number(phone_number):
                print(f"Invalid phone number for {contact_name}. Contact skipped.")
                continue

            cls(contact_name, phone_number)
            print(f"Contact {contact_name} added successfully.")


    def update_contact(self):
        new_name = input("Enter new name: ")
        new_number = input("Enter new phone number: ")
        if PhoneBook.validate_phone_number(new_number):
            self.name = new_name
            self.number = new_number
            print(f"Contact updated to: {self.name} - {self.number}")
        else:
            print("Invalid phone number. Update failed.")
        print(f"{self.name} : {self.number}")

    @classmethod
    def delete_all_contact(cls):
        cls.contact.clear()
        print("All contacts deleted successfully.")

    @classmethod
    def show_all_contact(cls):
        if len(cls.contact) == 0:
            print(f"No contacts in phone book")
        else:
            for con in cls.contact:
                con.show_contact()

    @classmethod
    def search_method(cls, name):
        if not cls.contact:
            print("No contacts in phone book")
            return
        search_name = name.strip().lower()
        for con in cls.contact:
            if search_name == con.name.lower():
                print(f"Found: {con.name} - {con.number}")
                return
        print(f"{name} not found in phone book.")

    def show_contact(self):
        print(f"Name: {self.name}, Phone: {self.number}")
