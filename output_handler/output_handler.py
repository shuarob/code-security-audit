"""
This module includes the OutputHandler class for writing output data in a CSV format.
It creates various output files for account summaries, suspicious transactions and transaction statistics.
"""

__author__ = "Joshua Robleza"
__version__ = "2.0"

import csv

class OutputHandler:
    """
    A class that's responsible for managing and writing account summaries, suspicious transaction, and transaction statistics.

    Attributes:
        __account_summaries (dict): a summary of an account and the account's history 
        __suspicious_transactions (list): transactions that are potentially suspicious 
        __transaction_statistics (dict): statistics of transaction type, and transaction made
    """

    def __init__(self, account_summaries: dict, 
                       suspicious_transactions: list, 
                       transaction_statistics: dict):
        """
        Initializes the class instance with data for account summaries, suspicious transactions, 
        and transaction statistics.
        
        Args:
            account_summaries (dict): A dictionary containing account summary information.
            suspicious_transactions (list): A list of suspicious transactions.
            transaction_statistics (dict): A dictionary containing transaction statistics.
        """
        self.__account_summaries = account_summaries
        self.__suspicious_transactions = suspicious_transactions
        self.__transaction_statistics = transaction_statistics
    
    @property
    def account_summaries(self) -> dict:
        """
        Returns the current account summaries.

        Returns:
            dict: A dictionary summarizing account data (balances, deposits, withdrawals).
        """
        return self.__account_summaries
    
    @property
    def suspicious_transactions(self) -> list:
        """
        Returns the list of suspicious transactions.

        Returns:
            list: A list of dictionaries representing suspicious transactions.
        """
        return self.__suspicious_transactions
    
    @property
    def transaction_statistics(self) -> dict:
        """
        Returns the current transaction statistics.

        Returns:
            dict: A dictionary containing statistics for different transaction types.
        """
        return self.__transaction_statistics

    def write_account_summaries_to_csv(self, file_path: str) -> None:
        """
        Writes the account summaries data to a CSV file.

        Args:
            file_path (str): The path where the CSV file should be written.
        """
        with open(file_path, "w", newline="") as output_file:
            writer = csv.writer(output_file)
            writer.writerow([
                "Account number", 
                "Balance", 
                "Total Deposits", 
                "Total Withdrawals"
            ])

            for account_number, summary in self.__account_summaries.items():
                writer.writerow([
                    account_number,
                    summary["balance"],
                    summary["total_deposits"],
                    summary["total_withdrawals"]
                ])

    def write_suspicious_transactions_to_csv(self, file_path: str) -> None:
        """
        Writes the suspicious transactions data to a CSV file.

        Args:
            file_path (str): The path where the CSV file should be written.
        """
        with open(file_path, "w", newline="") as output_file:
            writer = csv.writer(output_file)
            writer.writerow([
                "Transaction ID", 
                "Account number", 
                "Date", 
                "Transaction type", 
                "Amount", 
                "Currency", 
                "Description"
            ])

            for transaction in self.__suspicious_transactions:
                writer.writerow([
                    transaction["Transaction ID"],
                    transaction["Account number"],
                    transaction["Date"],
                    transaction["Transaction type"],
                    transaction["Amount"],
                    transaction["Currency"],
                    transaction["Description"]
                ])

    def write_transaction_statistics_to_csv(self, file_path: str) -> None:
        """
        Writes the transaction statistics data to a CSV file.

        Args:
            file_path (str): The path where the CSV file should be written.
        """        
        with open(file_path, "w", newline="") as output_file:
            writer = csv.writer(output_file)
            writer.writerow([
                "Transaction type", 
                "Total amount", 
                "Transaction count"
            ])

            for transaction_type, statistic in self.__transaction_statistics.items():
                writer.writerow([
                    transaction_type,
                    statistic["total_amount"],
                    statistic["transaction_count"]
                ])
    
    def filter_account_summaries(self, filter_field: str, filter_value: int, filter_mode: bool) -> list:
        """
        Filters the account summaries based on the given field, value, and mode.

        Args:
            filter_field (str): The field to filter by ('balance', 'total_deposits', 'total_withdrawals').
            filter_value (int): The value to compare the field against.
            filter_mode (bool): If True, filter for greater than or equal, else filter for less than or equal.

        Returns:
            list: A list of filtered account summaries.
        """

        # Source: Abid Ali Awan, 5 Ways of Filtering Python Lists, https://www.kdnuggets.com/2022/11/5-ways-filtering-python-lists.html, December 3, 2024 5:35 PM
        filtered_data = []
        for account_number, summary in self.__account_summaries.items():
            field_value = summary.get(filter_field)
            
            if field_value is not None:
                if filter_mode == True:
                    if field_value >= filter_value:
                        filtered_data.append(summary)
                else:
                    if field_value <= filter_value:
                        filtered_data.append(summary)
        return filtered_data
    
    def write_filtered_summaries_to_csv(self, filtered_data: list, file_path: str) -> None:
        """
        Writes the filtered account summaries to a CSV file.

        Args:
            filtered_data (list): The filtered data to write to the CSV file.
            file_path (str): The path where the CSV file should be written.
        """
        with open(file_path, "w", newline="") as output_file:
            writer = csv.writer(output_file)
            writer.writerow([
                "Account number", 
                "Balance", 
                "Total Deposits", 
                "Total Withdrawals"
            ])

            for summary in filtered_data:
                writer.writerow([
                    summary["account_number"],
                    summary["balance"],
                    summary["total_deposits"],
                    summary["total_withdrawals"]
                ])