"""This module includes the DataProcessor class for processing the input data, updating account summaries, checking for suspicious transactions, and maintaining transaction statistics, while also implementing a configurable logging mechanism.
"""

__author__ = "Lance"
__version__ = "1.0"

import logging

class DataProcessor:
    """
    DataProcessor processes a list of transactions, identifying suspicious transactions, 
    maintaining account summaries, and calculating transaction statistics.
    """

    LARGE_TRANSACTION_THRESHOLD = 10000
    """
    The large amount threshold that is flagged when met.
    """

    UNCOMMON_CURRENCIES = ["XRP", "LTC"]
    """
    The currencies flagged when used.
    """

    def __init__(self, 
                 transactions: list, 
                 logging_level: str = "WARNING", 
                 logging_format: str = "%(asctime)s - %(levelname)s - %(message)s", 
                 log_file: str = ""):
        """
        Initializes the class instance with the given list of transactions. Sets attribute
        structures to store account summaries, suspicious transactions, and transaction statistics.
        
        Args:
            transactions (list): A list of dictionaries representing transaction data.
            logging_level (str): The logging level. Default is WARNING.
            logging_format (str): The format for log messages. Default is "%(asctime)s - %(levelname)s - %(message)s".
            log_file (str): The file path to which logging will be written. Default is an empty string.
        """
        self.__transactions = transactions
        self.__account_summaries = {}
        self.__suspicious_transactions = []
        self.__transaction_statistics = {}
        
        # Configure logging
        logging.basicConfig(level=logging_level, format=logging_format, filename=log_file)

        self.logger = logging.getLogger(__name__)

    @property
    def input_data(self) -> list:
        """
        Provides access to the input transactions.

        Returns:
            list: The list of input transactions.
        """
        return self.__transactions
    
    @property
    def account_summaries(self) -> dict:
        """
        Provides access to the processed account summaries.

        Returns:
            dict: A dictionary summarizing account data (balances, deposits, withdrawals).
        """
        return self.__account_summaries
    
    @property
    def suspicious_transactions(self) -> list:
        """
        Provides access to the list of suspicious transactions identified during processing.

        Returns:
            list: A list of dictionaries representing suspicious transactions.
        """
        return self.__suspicious_transactions
    
    @property
    def transaction_statistics(self) -> dict:
        """
        Provides access to statistics about the transactions.

        Returns:
            dict: A dictionary containing statistics for different transaction types.
        """
        return self.__transaction_statistics

    def process_data(self) -> dict:
        """
        Processes the transaction data by updating account summaries, checking for suspicious transactions, 
        and computing transaction statistics.
        
        Returns:
            dict: A dictionary containing account summaries, suspicious transactions, and transaction statistics.
        """
        for transaction in self.__transactions:
            self.update_account_summary(transaction)
            self.check_suspicious_transactions(transaction)
            self.update_transaction_statistics(transaction)

        self.logger.info('Data Processing Complete')

        return {
            "account_summaries": self.__account_summaries,
            "suspicious_transactions": self.__suspicious_transactions,
            "transaction_statistics": self.__transaction_statistics
        }

    def update_account_summary(self, transaction: dict) -> None:
        """
        Updates account summaries based on the given transaction. Adjusts balances and counts
        deposits and withdrawals for that instance.
        
        Args:
            transaction (dict): A dictionary containing transaction details.
        """
        account_number = transaction["Account number"]
        transaction_type = transaction["Transaction type"]
        amount = float(transaction["Amount"])

        # Initialize account summary if it does not exist
        if account_number not in self.__account_summaries:
            self.__account_summaries[account_number] = {
                "account_number": account_number,
                "balance": 0,
                "total_deposits": 0,
                "total_withdrawals": 0
            }

        # Update balance and totals based on transaction type
        if transaction_type == "deposit":
            self.__account_summaries[account_number]["balance"] += amount
            self.__account_summaries[account_number]["total_deposits"] += amount
        elif transaction_type == "withdrawal":
            self.__account_summaries[account_number]["balance"] -= amount
            self.__account_summaries[account_number]["total_withdrawals"] += amount

        self.logger.info(f'Account summary updated: {account_number}')

    def check_suspicious_transactions(self, transaction: dict) -> None:
        """
        Checks for flagged transactions, add to suspicious list when found
        
        Args:
            transaction (dict): A dictionary containing transaction details.
        """
        amount = float(transaction["Amount"])
        currency = transaction["Currency"]

        # Flag transactions exceeding the threshold or using uncommon currencies
        if amount > self.LARGE_TRANSACTION_THRESHOLD \
            or currency in self.UNCOMMON_CURRENCIES:
            self.__suspicious_transactions.append(transaction)
            self.logger.warning(f'Suspicious transaction: {transaction}')

    def update_transaction_statistics(self, transaction: dict) -> None:
        """
        Updates statistical information for transactions.

        Args:
            transaction (dict): A dictionary containing transaction details.
        """
        transaction_type = transaction["Transaction type"]
        amount = float(transaction["Amount"])

        # Initialize statistics for new transaction types
        if transaction_type not in self.__transaction_statistics:
            self.__transaction_statistics[transaction_type] = {
                "total_amount": 0,
                "transaction_count": 0
            }

        # Update statistics with the transaction amount
        self.__transaction_statistics[transaction_type]["total_amount"] += amount
        self.__transaction_statistics[transaction_type]["transaction_count"] += 1

        self.logger.info(f'Updated transaction statistics for: {transaction_type}')

    def get_average_transaction_amount(self, transaction_type: str) -> float:
        """
        Calculates the average transaction amount for a specified transaction type.

        Args:
            transaction_type (str): The type of transaction (e.g., 'deposit', 'withdrawal').

        Returns:
            float: The average amount for the given transaction type. Returns 0 if no transactions exist.
        """
        total_amount = self.__transaction_statistics[transaction_type]["total_amount"]
        transaction_count = self.__transaction_statistics[transaction_type]["transaction_count"]
    
        return 0 if transaction_count == 0 else total_amount / transaction_count
