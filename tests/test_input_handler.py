"""
Unit tests for the InputHandler class. 
"""

__author__ = " Aum Mistry"
__version__ = " 1.0 "

import unittest
from unittest import TestCase
from unittest.mock import patch, mock_open
from input_handler.input_handler import InputHandler


class InputHandlerTests(TestCase):
    """Defines the unit tests for the InputHandler class."""

    def setUp(self):
        """Set up mock data and file paths for testing."""
        # File paths for CSV and JSON inputs
        self.csv_file_path = "data/transactions.csv"
        self.json_file_path = "data/transactions.json"
        
        # Mock contents of a CSV file
        self.FILE_CONTENTS_CSV = (
            "Transaction ID,Account number,Date,Transaction type,Amount,Currency,Description\n"
            "1,1001,2023-03-01,deposit,1000,CAD,Salary\n"
            "2,1002,2023-03-01,deposit,1500,CAD,Salary\n"
            "3,1001,2023-03-02,withdrawal,200,CAD,Groceries"
        )
        
        # Mock contents of a JSON file
        self.FILE_CONTENTS_JSON = (
            '[{"Transaction ID": 1, "Account number": 1001, "Date": "2023-03-01", '
            '"Transaction type": "deposit", "Amount": 1000, "Currency": "CAD", "Description": "Salary"}]'
        )

    def test_get_file_format(self):
        """Test that the correct file format is detected from file extensions."""
        # Create an InputHandler for a CSV file
        handler = InputHandler(self.csv_file_path)
        self.assertEqual(handler.get_file_format(), "csv")
        
        # Create an InputHandler for a JSON file
        handler = InputHandler(self.json_file_path)
        self.assertEqual(handler.get_file_format(), "json")

    def test_read_csv_file_not_found(self):
        """Test handling of missing CSV file."""
        with patch("os.path.isfile", return_value=False):
            handler = InputHandler(self.csv_file_path)
            with self.assertRaises(FileNotFoundError):
                handler.read_csv_data()  # Expecting a FileNotFoundError

    def test_read_csv_data_valid_file(self):
        """Test that valid CSV data is correctly read and parsed."""
        with patch("os.path.isfile", return_value=True):
            with patch("builtins.open", mock_open(read_data=self.FILE_CONTENTS_CSV)):
                # Create an InputHandler instance
                handler = InputHandler(self.csv_file_path)
                transactions = handler.read_csv_data()

                # Validate the number of transactions and their contents
                self.assertEqual(len(transactions), 3)  # Check total rows
                self.assertEqual(transactions[0]["Transaction ID"], "1")  # Check first row
                self.assertEqual(transactions[1]["Amount"], "1500")  # Check second row

    def test_read_input_data_csv(self):
        """Test the generic read_input_data method with a CSV file."""
        with patch("os.path.isfile", return_value=True):
            with patch("builtins.open", mock_open(read_data=self.FILE_CONTENTS_CSV)):
                # Create an InputHandler instance
                handler = InputHandler(self.csv_file_path)
                transactions = handler.read_input_data()

                # Validate the number of transactions and specific fields
                self.assertEqual(len(transactions), 3)
                self.assertEqual(transactions[1]["Transaction type"], "deposit")
                self.assertEqual(transactions[2]["Currency"], "CAD")

    def test_read_input_data_json_file(self):
        """Test the generic read_input_data method with a JSON file."""
        with patch("os.path.isfile", return_value=True):
            with patch("builtins.open", mock_open(read_data=self.FILE_CONTENTS_JSON)):
                # Create an InputHandler instance
                handler = InputHandler(self.json_file_path)
                transactions = handler.read_input_data()

                # Validate the data type and contents
                self.assertIsInstance(transactions, list)
                self.assertEqual(len(transactions), 1)
                self.assertEqual(transactions[0]["Transaction ID"], 1)

    def test_read_input_data_unsupported_format(self):
        """Test behavior when the file format is unsupported."""
        # Create an InputHandler for a TXT file
        handler = InputHandler("data/transactions.txt")
        
        # Expect an empty list for unsupported formats
        transactions = handler.read_input_data()
        self.assertEqual(transactions, [])

    def test_data_validation_valid_transactions(self):
        """Test that only valid transactions are returned."""
        handler = InputHandler(self.csv_file_path)

        # Sample transactions with both valid and invalid data
        transactions = [
            {"Transaction ID": "1", "Account number": "1001", "Date": "2023-03-01", "Transaction type": "deposit", "Amount": "1000", "Currency": "CAD", "Description": "Salary"},
            {"Transaction ID": "2", "Account number": "1002", "Date": "2023-03-01", "Transaction type": "transfer", "Amount": "200", "Currency": "CAD", "Description": "Transfer"},
            {"Transaction ID": "3", "Account number": "1003", "Date": "2023-03-01", "Transaction type": "withdrawal", "Amount": "-50", "Currency": "CAD", "Description": "Error"},
            {"Transaction ID": "4", "Account number": "1004", "Date": "2023-03-01", "Transaction type": "deposit", "Amount": "invalid", "Currency": "CAD", "Description": "Error"},
            {"Transaction ID": "5", "Account number": "1005", "Date": "2023-03-01", "Transaction type": "invalid_type", "Amount": "300", "Currency": "CAD", "Description": "Error"}
        ]

        # Apply the validation method to filter out invalid transactions
        valid_transactions = handler.data_validation(transactions)

        # Check that only valid transactions are included
        self.assertEqual(len(valid_transactions), 2)  # Only two valid transactions (ID 1 and 2)
        self.assertEqual(valid_transactions[0]["Transaction ID"], "1")
        self.assertEqual(valid_transactions[1]["Transaction ID"], "2")

    def test_data_validation_invalid_amount(self):
        """Test that transactions with invalid amounts are excluded."""
        handler = InputHandler(self.csv_file_path)

        # Sample transactions with both valid and invalid amounts
        transactions = [
            {"Transaction ID": "1", "Account number": "1001", "Date": "2023-03-01", "Transaction type": "deposit", "Amount": "-1000", "Currency": "CAD", "Description": "Salary"},
            {"Transaction ID": "2", "Account number": "1002", "Date": "2023-03-01", "Transaction type": "withdrawal", "Amount": "100", "Currency": "USD", "Description": "Groceries"},
            {"Transaction ID": "3", "Account number": "1003", "Date": "2023-03-01", "Transaction type": "deposit", "Amount": "1000", "Currency": "CAD", "Description": "Bonus"},
            {"Transaction ID": "4", "Account number": "1004", "Date": "2023-03-01", "Transaction type": "withdrawal", "Amount": "not_a_number", "Currency": "CAD", "Description": "Rent"}
        ]
        
        # Apply the validation method to filter out transactions with invalid amounts
        valid_transactions = handler.data_validation(transactions)

        # Verify that invalid amount transactions are excluded
        self.assertEqual(len(valid_transactions), 2)
        self.assertEqual(valid_transactions[0]["Transaction ID"], "2")  # Valid transaction with ID 2
        self.assertEqual(valid_transactions[1]["Transaction ID"], "3")  # Valid transaction with ID 3

    def test_data_validation_invalid_transaction_type(self):
        """Test that transactions with invalid transaction types are excluded."""
        handler = InputHandler(self.csv_file_path)

        # Sample transactions with valid and invalid transaction types
        transactions = [
            {"Transaction ID": "1", "Account number": "1001", "Date": "2023-03-01", "Transaction type": "deposit", "Amount": "500", "Currency": "CAD", "Description": "Salary"},
            {"Transaction ID": "2", "Account number": "1002", "Date": "2023-03-01", "Transaction type": "transfer", "Amount": "200", "Currency": "USD", "Description": "Transfer"},
            {"Transaction ID": "3", "Account number": "1003", "Date": "2023-03-01", "Transaction type": "invalid", "Amount": "300", "Currency": "CAD", "Description": "Invalid Type"}
        ]

         # Apply the validation method to exclude transactions with invalid types
        valid_transactions = handler.data_validation(transactions)

        # Verify that invalid transaction type transactions are excluded
        self.assertEqual(len(valid_transactions), 2)
        self.assertEqual(valid_transactions[0]["Transaction ID"], "1")
        self.assertEqual(valid_transactions[1]["Transaction ID"], "2")
        
        
if __name__ == "__main__":
    unittest.main()