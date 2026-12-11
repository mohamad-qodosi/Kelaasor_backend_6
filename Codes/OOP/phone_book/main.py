from phone_book import PhoneBook

my_phone_book = PhoneBook()
my_phone_book.show_contacts()
my_phone_book.add_contact(
    "Moahammad",
    "Ghoddosi",
    "09123456789"
)
my_phone_book.add_contact(
    "Hamed",
    "Abedini",
    "09987654321"
)
my_phone_book.show_contacts()
print("-" * 20)
my_phone_book.search_contact_by_phone_number("0912").show_contact()
my_phone_book.search_contact_by_phone_number("09987654321", exact=True).show_contact()
my_phone_book.search_contact_by_phone_number("0912", exact=True).show_contact()