class Contact:
    def __init__(self, first_name, last_name, phone_number:str):
        self.first_name = first_name
        self.last_name = last_name
        self.set_phone_number(phone_number)

    def get_full_name(self):
        return self.first_name + " " + self.last_name

    def get_phone_number(self):
        return self.phone_number

    def set_phone_number(self, phone_number):
        assert phone_number.startswith("09")
        assert len(phone_number) == 11
        self.phone_number = phone_number

    def name_starts_with(self, search_string):
        if self.first_name.startswith(search_string):
            return True
        if self.last_name.startswith(search_string):
            return True
        return False

    def phone_number_starts_with(self, search_string):
        if self.phone_number.startswith(search_string):
            return True
        return False

    def show_contact(self):
        print(self.get_full_name() + ": " + self.phone_number)