from contact import Contact
from oop.phone_book.contact import Contact


class PhoneBook:
    def __init__(self):
        self.contacts: list[Contact] = []

    def add_contact(self, first_name, last_name, phone_number):
        new_contact = Contact(first_name, last_name, phone_number)
        self.contacts.append(new_contact)

    def show_contacts(self):
        for contact in self.contacts:
            contact.show_contact()

    def search_contact_by_phone_number(self, phone_number, exact=False):
        for contact in self.contacts:
            if exact:
                if contact.get_phone_number() == phone_number:
                    return contact
            else:
                if contact.phone_number_starts_with(phone_number):
                    return contact
        return None

