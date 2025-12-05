"""
This module includes the unit tests for the OutputHandler class.
"""

__author__ = "Joshua Robleza"
__version__ = "2.0"

from unittest import TestCase, main
from unittest.mock import patch, mock_open
from output_handler.output_handler import OutputHandler

class TestOutputHandler(TestCase):
    """Defines the unit tests for the OutputHandler class."""

    def setUp(self):
        """This function is invoked before executing a unit test
        function.

        The following class attributes have been provided to reduce the 
        amount of code needed when creating OutputHandler class objects 
        in the tests that follow.  
        
        Example:
            >>> OutputHandler(self.account_summaries, 
                              self.suspicious_transactions, 
                              self.transaction_statistics)
        """
        self.account_summaries = { 
            "1001": {
                "account_number": "1001", 
                "balance": 50, 
                "total_deposits": 100, 
                "total_withdrawals": 50
            },
            "1002": {
                "account_number": "2", 
                "balance": 200, 
                "total_deposits": 200, 
                "total_withdrawals": 0
            }
        }

        self.suspicious_transactions = [
            {
                "Transaction ID": "1",
                "Account number": "1001",
                "Date": "2023-03-14",
                "Transaction type": "deposit",
                "Amount": 250,
                "Currency": "XRP",
                "Description": "crypto investment"
            }
        ]

        self.transaction_statistics = {
            "deposit": {
                "total_amount": 300, 
                "transaction_count": 2
            }, 
            "withdrawal": {
                "total_amount": 50, 
                "transaction_count": 1
            }
        }
        self.output_handler = OutputHandler(self.account_summaries, self.suspicious_transactions, self.transaction_statistics)
    # Define unit test functions below
    
    def test_init(self):
        """Test the initialization of the OutputHandler class."""

        # Test that the object is correctly initialized.
        self.assertEqual(self.output_handler._OutputHandler__account_summaries, self.account_summaries)
        self.assertEqual(self.output_handler._OutputHandler__suspicious_transactions, self.suspicious_transactions)
        self.assertEqual(self.output_handler._OutputHandler__transaction_statistics, self.transaction_statistics)

    def test_account_summaries(self):
        """Test the account_summaries property."""

        self.assertEqual(self.output_handler._OutputHandler__account_summaries, self.account_summaries)

    def test_suspicious_transactions(self):
        """Test the suspicious_transactions property."""

        self.assertEqual(self.output_handler._OutputHandler__suspicious_transactions, self.suspicious_transactions)

    def test_transaction_statistics(self):
        """Test the transaction_statistics property."""

        self.assertEqual(self.output_handler._OutputHandler__transaction_statistics, self.transaction_statistics)

    def test_write_account_summaries_to_csv(self):
        """Test that the write_account_summaries_to_csv method writes the correct CSV content."""
        with patch("builtins.open", mock_open()) as mocked_open:
            self.output_handler.write_account_summaries_to_csv("test.csv")

            mocked_open.assert_called_once_with("test.csv", "w", newline="")

            mock_file = mocked_open()

            # The number of write calls should be 3 (1 header row + 2 data rows)
            self.assertEqual(mock_file.write.call_count, 3)

    def test_write_suspicious_transactions_to_csv(self):
        """Test that the write_suspicious_transactions_to_csv method writes the correct CSV content."""
        with patch("builtins.open", mock_open()) as mocked_open:
            self.output_handler.write_suspicious_transactions_to_csv("test.csv")

            mocked_open.assert_called_once_with("test.csv", "w", newline="")

            mock_file = mocked_open()

            # The number of write calls should be 2 (1 header row + 1 data row)
            self.assertEqual(mock_file.write.call_count, 2)

    def test_write_transaction_statistics_to_csv(self):
        """Test that the write_transaction_statistics_to_csv method writes the correct CSV content."""
        with patch("builtins.open", mock_open()) as mocked_open:
            self.output_handler.write_transaction_statistics_to_csv("test.csv")

            mocked_open.assert_called_once_with("test.csv", "w", newline="")

            mock_file = mocked_open()

            # The number of write calls should be 3 (1 header row + 2 data rows)
            self.assertEqual(mock_file.write.call_count, 3)
    
    def test_filter_account_summaries_true(self):
        """Test if the filtered account summary is True"""
        filtered_data = self.output_handler.filter_account_summaries("balance", 1000, True)

        # Filter out the account with balance less than 1000
        self.assertEqual(len(filtered_data), 0)  

    def test_filter_account_summaries_false(self):
        """Test if the filtered account summary is False"""    
        filtered_data = self.output_handler.filter_account_summaries("balance", 1000, False)
        
        # Filter out accounts with balance greater than 1000
        self.assertEqual(len(filtered_data), 2) 
    
    def test_write_filtered_summaries_to_csv(self):
        """Test that the write_filtered_summaries_to_csv method writes the correct CSV content."""
        filtered_data = self.output_handler.filter_account_summaries("balance", 1000, True)

        # Verify that the open function was called correctly
        with patch("builtins.open", mock_open()) as mocked_open:
            self.output_handler.write_filtered_summaries_to_csv(filtered_data, "filtered_output.csv")

            mocked_open.assert_called_once_with("filtered_output.csv", "w", newline="")

            mock_file = mocked_open()
            
            self.assertEqual(mock_file.write.call_count, 1)  

if __name__ == "__main__":
    main()