from collections import UserDict


class Field:
    """Base class for record fields"""
    def __init__(self, value):
        self.value = value

    def __str__(self):
        return str(self.value)


class Name(Field):
    """Class for storing contact name. Required field."""
    def __init__(self, value):
        if not value or not value.strip():
            raise ValueError("Name cannot be empty")
        super().__init__(value)


class Phone(Field):
    """Class for storing phone number with format validation (10 digits)"""
    def __init__(self, value):
        if not self.validate(value):
            raise ValueError("Phone number must contain exactly 10 digits")
        super().__init__(value)

    @staticmethod
    def validate(phone):
        """Validate phone number format - must be exactly 10 digits"""
        return phone.isdigit() and len(phone) == 10


class Record:
    """Class for storing contact information including name and phone list"""
    def __init__(self, name):
        self.name = Name(name)
        self.phones = []

    def add_phone(self, phone):
        """Add a phone number to the contact"""
        phone_obj = Phone(phone)
        self.phones.append(phone_obj)

    def remove_phone(self, phone):
        """Remove a phone number from the contact"""
        phone_to_remove = self.find_phone(phone)
        if phone_to_remove:
            self.phones.remove(phone_to_remove)
        else:
            raise ValueError(f"Phone {phone} not found")

    def edit_phone(self, old_phone, new_phone):
        """Edit an existing phone number"""
        phone_to_edit = self.find_phone(old_phone)
        if phone_to_edit:
            # Validate new phone before editing
            if not Phone.validate(new_phone):
                raise ValueError("New phone number must contain exactly 10 digits")
            phone_to_edit.value = new_phone
        else:
            raise ValueError(f"Phone {old_phone} not found")

    def find_phone(self, phone):
        """Find and return a phone number object"""
        for phone_obj in self.phones:
            if phone_obj.value == phone:
                return phone_obj
        return None

    def __str__(self):
        return f"Contact name: {self.name.value}, phones: {'; '.join(p.value for p in self.phones)}"


class AddressBook(UserDict):
    """Class for storing and managing contact records"""

    def add_record(self, record):
        """Add a record to the address book"""
        self.data[record.name.value] = record

    def find(self, name):
        """Find and return a record by name"""
        return self.data.get(name)

    def delete(self, name):
        """Delete a record by name"""
        if name in self.data:
            del self.data[name]
        else:
            raise KeyError(f"Contact {name} not found")


# Test code
if __name__ == "__main__":
    # Create new address book
    book = AddressBook()

    # Create record for John
    john_record = Record("John")
    john_record.add_phone("1234567890")
    john_record.add_phone("5555555555")

    # Add John's record to address book
    book.add_record(john_record)

    # Create and add new record for Jane
    jane_record = Record("Jane")
    jane_record.add_phone("9876543210")
    book.add_record(jane_record)

    # Print all records in the book
    print("All contacts in address book:")
    for name, record in book.data.items():
        print(record)

    print("\n" + "="*50 + "\n")

    # Find and edit phone for John
    john = book.find("John")
    john.edit_phone("1234567890", "1112223333")

    print("After editing John's phone:")
    print(john)  # Output: Contact name: John, phones: 1112223333; 5555555555

    print("\n" + "="*50 + "\n")

    # Search for specific phone in John's record
    found_phone = john.find_phone("5555555555")
    print(f"{john.name}: {found_phone}")  # Output: 5555555555

    print("\n" + "="*50 + "\n")

    # Delete Jane's record
    book.delete("Jane")

    print("After deleting Jane:")
    for name, record in book.data.items():
        print(record)

    print("\n" + "="*50 + "\n")
