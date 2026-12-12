
import unittest
from contextlib import redirect_stdout
from io import StringIO
from unittest.mock import patch

from phone_book_app import PhoneBook
from employee import Employee
from class_variable import Student


class TestStudent(unittest.TestCase):

    def test_study_method(self):
        student = Student("Tom", 20, 2000)
        output = StringIO()

        with redirect_stdout(output):
            student.study(4)

        self.assertIn("Tom study 4 hours daily.", output.getvalue())


class TestPhoneBook(unittest.TestCase):

    def setUp(self):
        # Reset contacts before every test
        PhoneBook.contact.clear()

    def test_contact_creation(self):
        pb = PhoneBook("Alice", "12345678")

        self.assertEqual(len(PhoneBook.contact), 1)
        self.assertEqual(PhoneBook.contact[0].name, "Alice")
        self.assertEqual(PhoneBook.contact[0].number, "12345678")

    def test_phone_number_validation(self):
        self.assertTrue(PhoneBook.validate_phone_number("12345678"))
        self.assertFalse(PhoneBook.validate_phone_number("1234567"))
        self.assertFalse(PhoneBook.validate_phone_number("12345abc"))

    def test_update_contact(self):
        pb = PhoneBook("Bob", "87654321")
        output = StringIO()

        with patch("builtins.input", side_effect=["Robert", "1234567890"]):
            with redirect_stdout(output):
                pb.update_contact()

        self.assertEqual(pb.name, "Robert")
        self.assertEqual(pb.number, "1234567890")

    def test_update_contact_invalid_number(self):
        pb = PhoneBook("Bob", "87654321")
        output = StringIO()

        with patch("builtins.input", side_effect=["Robert", "12345abc"]):
            with redirect_stdout(output):
                pb.update_contact()

        self.assertEqual(pb.name, "Bob")
        self.assertEqual(pb.number, "87654321")
        self.assertIn("Invalid phone number", output.getvalue())

    def test_delete_all_contact(self):
        PhoneBook("Charlie", "11111111")
        PhoneBook("David", "22222222")

        PhoneBook.delete_all_contact()

        self.assertEqual(len(PhoneBook.contact), 0)

    
    def test_search_method_found(self):
        """Verify that an existing contact can be found."""
        PhoneBook("Frank", "33333333")
        output = StringIO()

        with redirect_stdout(output):
            PhoneBook.search_method("Frank")

        self.assertIn(
            "Found: Frank - 33333333",
            output.getvalue()
        )

    def test_search_method_not_found(self):
        """Verify that a missing contact returns the not-found message."""
        PhoneBook("Eve", "44444444")
        output = StringIO()

        with redirect_stdout(output):
            PhoneBook.search_method("Frank")

        self.assertIn(
            "Frank not found in phone book.",
            output.getvalue()
        )

    def test_search_empty_phonebook(self):
        """Verify search behavior when no contacts exist."""
        output = StringIO()

        with redirect_stdout(output):
            PhoneBook.search_method("Frank")

        self.assertIn(
            "No contacts in phone book",
            output.getvalue()
        )

    
    def test_add_one_contact(self):
        output = StringIO()

        with patch(
            "builtins.input",
            side_effect=["1", "Frank", "12345678"],
        ):
            with redirect_stdout(output):
                PhoneBook.add_contact()

        self.assertEqual(len(PhoneBook.contact), 1)
        self.assertEqual(PhoneBook.contact[0].name, "Frank")
        self.assertEqual(PhoneBook.contact[0].number, "12345678")
        self.assertIn("Contact Frank added successfully.", output.getvalue())

    def test_add_multiple_contacts(self):
        with patch(
            "builtins.input",
            side_effect=[
                "2",
                "Frank", "12345678",
                "Grace", "87654321",
            ],
        ):
            with redirect_stdout(StringIO()):
                PhoneBook.add_contact()

        self.assertEqual(len(PhoneBook.contact), 2)
        self.assertEqual(
            [contact.name for contact in PhoneBook.contact],
            ["Frank", "Grace"],
        )

    def test_add_contact_invalid_phone_number(self):
        output = StringIO()

        with patch(
            "builtins.input",
            side_effect=["1", "Frank", "123abc"],
        ):
            with redirect_stdout(output):
                PhoneBook.add_contact()

        self.assertEqual(len(PhoneBook.contact), 0)
        self.assertIn("Invalid phone number", output.getvalue())

    def test_add_contact_invalid_count(self):
        output = StringIO()

        with patch("builtins.input", side_effect=["abc"]):
            with redirect_stdout(output):
                PhoneBook.add_contact()

        self.assertEqual(len(PhoneBook.contact), 0)
        self.assertIn("Invalid input", output.getvalue())




class TestEmployee(unittest.TestCase):

    def test_employee_info(self):
        emp = Employee("Sam", 200000)
        output = StringIO()

        with redirect_stdout(output):
            emp.info()
            emp.info("Mumbai")

        self.assertIn(
            "Employee Sam living in Delhi.", output.getvalue()
        )
        self.assertIn(
            "Employee Sam living in Mumbai.", output.getvalue()
        )

    def test_get_department(self):
        output = StringIO()

        with redirect_stdout(output):
            Employee.get_department()

        self.assertIn(
            "Department of class: ['IT', 'Operation', 'HR', 'Admin']",
            output.getvalue()
        )

    def test_greet(self):
        output = StringIO()

        with redirect_stdout(output):
            Employee.greet()

        self.assertIn(
            "Welcome to our Company", output.getvalue()
        )


if __name__ == "__main__":
    unittest.main()
