"""
This module includes the InputHandler class for reading and validating input data 
in various formats like CSV and JSON. It verifies the existence of input files and manage
erros in a user-friendly manner.

"""

__author__ = "Aum Mistry"
__version__ = "1.0"

import csv
import json
from os import path

class InputHandler:
    """
    A class for handling input of finacial transaction data.
    This class imports data from CSV and JSON files and provides the capability to 
    interpret and present the data as collection of transaction records.
    
    """

    def __init__(self, file_path: str):
        """
        Inatializes the InputHandler uisng specified file path for the input data.
        
        Arguments: 
            file_path(str): the location of the input file.
        """
        self.__file_path = file_path

    @property
    def file_path(self) -> str:
        """
        Returns the file path of the input data.
        
        Returns: 
            str: The file path of the input data
        """
        return self.__file_path

    def get_file_format(self) -> str:
        """
        Identifies the file type of the input file according to its extension. 
        
        Returns: 
            str: The format of the file, CSV or JSON 
            
        Raises: 
            ValueError: if the format of the file is not supported.
        """
        return self.__file_path.split(".")[-1]

    def read_input_data(self) -> list:
        """ Reads the input data from the file and returns a list of valid transactions."""
        transactions = []
        file_format = self.get_file_format()
        
        if file_format == "csv":
            transactions =  self.read_csv_data()
        elif file_format == "json":
            transactions = self.read_json_data()
        return transactions

    def read_csv_data(self) -> list:
        """
        Reads the input data from the given file and returns in the form of a list.
        The method identifies the file type and invokes the suitable reader method. 
        
        Returns:
            list: a list of transaction records. 
        Raises: 
            FileNotFoundError: if the indicated file cannot be found. 
            ValueError: if the file format is not supported.
            
        """
        if not path.isfile(self.__file_path):
            raise FileNotFoundError(f"File: {self.__file_path} does not exist.")

        transactions = []

        with open(self.__file_path, "r") as input_file:
            reader = csv.DictReader(input_file)
            for row in reader:
                transactions.append(row)
            
        return transactions
            
    def read_json_data(self) -> list:
        """
        Reads transaction information from a CSV file. 
        
        Returns: 
            list: an array of transaction entries with each entry represnted as a dictionary. 
        Raises: 
            FileNotFoundError: if the specified CSV file cannot be located. 
        """
        # Research the json.load function so that you 
        # understand the format of the data once it is
        # placed into input_data
        if not path.isfile(self.__file_path):
            raise FileNotFoundError(f"File: {self.__file_path} does not exist.")

        with open(self.__file_path, "r") as input_file:
            transactions = json.load(input_file)

        return transactions
    
    def data_validation(self, transactions: list) -> list:
        """
        Checks the transaction records against the following conditions:
        - 'Amount' must be a numeric value (either int or float) that is non-negative.
        - 'Transaction type' must belong to the set ['deposit', 'withdrawal', 'transfer']

        Arguments:
            transactions (list): A list containing dictionaries that represent transaction records.

        Returns:
            list: A filtered list of valid transactions.
        """
        valid_transactions = []
        valid_transaction_types = ["deposit", "withdrawal", "transfer"]

        for transaction in transactions:
            # Validate the 'Amount' field
            try:
                amount = float(transaction["Amount"])
                if amount < 0:
                    continue  # Skip invalid transaction (negative amount)
            except ValueError:
                continue  # Skip invalid transaction (non-numeric amount)

            # Validate the 'Transaction type' field
            if transaction["Transaction type"].lower() not in valid_transaction_types:
                continue  # Skip invalid transaction (incorrect transaction type)

            # Add the valid transaction to the list
            valid_transactions.append(transaction)

        return valid_transactions