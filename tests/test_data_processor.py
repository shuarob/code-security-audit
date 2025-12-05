"""
This module includes the test cases for the DataProcessor class.
"""

__author__ = "Lance"
__version__ = "1.0"

import unittest
from unittest import TestCase
from data_processor.data_processor import DataProcessor

class TestDataProcessor(TestCase):
    """Defines the unit tests for the DataProcessor class."""

    def setUp(self):
        """This function is invoked before executing a unit test
        function.

        The following class attribute has been provided to reduce the 
        amount of code needed when creating DataProcessor class objects 
        in the tests that follow.  
        
        Example:
            >>> data_processor = DataProcessor(self.transactions)
        """
        self.transactions = [
            {
                "Transaction ID": "1",
                "Account number": "1001",
                "Date": "2023-03-01",
                "Transaction type": "deposit",
                "Amount": 1000,
                "Currency": "CAD",
                "Description": "Salary"
            }, 
            {
                "Transaction ID": "2",
                "Account number": "1002",
                "Date": "2023-03-01",
                "Transaction type": "withdrawal",
                "Amount": 500,
                "Currency": "CAD",
                "Description": "Bill payment"
            }
        ]
        self.data_processor = DataProcessor(self.transactions)

    def test_update_account_summary_deposit(self):
        """Test case for update_account_summary when the transaction type is deposit."""
        # Arrange
        deposit_transaction = self.transactions[0]

        # Act
        self.data_processor.update_account_summary(deposit_transaction)
        account_summary = self.data_processor.account_summaries["1001"]

        # Assert
        self.assertEqual(account_summary["balance"], 1000, "Balance should match the deposit amount.")
        self.assertEqual(account_summary["total_deposits"], 1000, "Total deposits should match the deposit amount.")
        self.assertEqual(account_summary["total_withdrawals"], 0, "Total withdrawals should remain zero.")

    def test_update_account_summary_withdrawal(self):
        """Test case for update_account_summary when the transaction type is withdrawal."""
        # Arrange
        withdrawal_transaction = self.transactions[1]

        # Act
        self.data_processor.update_account_summary(withdrawal_transaction)
        account_summary = self.data_processor.account_summaries["1002"]

        # Assert
        self.assertEqual(account_summary["balance"], -500, "Balance should reflect the withdrawal amount.")
        self.assertEqual(account_summary["total_deposits"], 0, "Total deposits should remain zero.")
        self.assertEqual(account_summary["total_withdrawals"], 500, "Total withdrawals should match the withdrawal amount.")

    def test_check_suspicious_transactions_large_amount(self):
        """Test case for check_suspicious_transactions when the transaction amount is greater than the threshold."""
        # Arrange
        large_transaction = {
            "Transaction ID": "3",
            "Account number": "1003",
            "Date": "2023-03-02",
            "Transaction type": "deposit",
            "Amount": 20000,
            "Currency": "CAD",
            "Description": "Investment"
        }

        # Act
        self.data_processor.check_suspicious_transactions(large_transaction)

        # Assert
        self.assertIn(large_transaction, self.data_processor.suspicious_transactions, "Transaction should be marked as suspicious.")

    def test_check_suspicious_transactions_uncommon_currency(self):
        """Test case for check_suspicious_transactions when the currency is uncommon."""
        # Arrange
        uncommon_currency_transaction = {
            "Transaction ID": "4",
            "Account number": "1004",
            "Date": "2023-03-02",
            "Transaction type": "deposit",
            "Amount": 500,
            "Currency": "XRP",
            "Description": "Crypto purchase"
        }

        # Act
        self.data_processor.check_suspicious_transactions(uncommon_currency_transaction)

        # Assert
        self.assertIn(uncommon_currency_transaction, self.data_processor.suspicious_transactions, "Transaction should be marked as suspicious.")

    def test_check_suspicious_transactions_not_suspicious(self):
        """Test case for check_suspicious_transactions when the transaction is not suspicious."""
        # Arrange
        non_suspicious_transaction = self.transactions[0]

        # Act
        self.data_processor.check_suspicious_transactions(non_suspicious_transaction)

        # Assert
        self.assertNotIn(non_suspicious_transaction, self.data_processor.suspicious_transactions, "Transaction should not be marked as suspicious.")

    def test_update_transaction_statistics(self):
        """Test case for update_transaction_statistics when a transaction type is specified."""
        # Arrange
        deposit_transaction = self.transactions[0]

        # Act
        self.data_processor.update_transaction_statistics(deposit_transaction)
        transaction_statistics = self.data_processor.transaction_statistics["deposit"]

        # Assert
        self.assertEqual(transaction_statistics["total_amount"], 1000, "Total amount should match the deposit amount.")
        self.assertEqual(transaction_statistics["transaction_count"], 1, "Transaction count should be incremented by 1.")

    def test_update_transaction_statistics_logging(self):
        """Test case with the purpose of checking if the logging functions properly."""
        # Arrange
        deposit_transaction = self.transactions[0]

        # Act
        with self.assertLogs(self.data_processor.logger, level='INFO') as log:
            self.data_processor.update_transaction_statistics(deposit_transaction)
        
        # Assert
        self.assertIn("INFO:data_processor.data_processor:Updated transaction statistics for: deposit", log.output)

if __name__ == "__main__":
    unittest.main()
