# Expense Tracker

#### Video Demo: [https://youtube.com/shorts/F_2PXKgV1fA?feature=share]

#### Description:

Expense Tracker is a command-line application written in Python that allows users to manage their personal expenses. The application allows users to add expenses, view registered expenses, delete expenses, calculate the total amount spent, and search expenses by category.

The project was designed to provide a simple way to keep track of personal spending from the command line. Each expense contains a category, an amount, a date, and a description. The user interacts with the program through a menu that provides access to the main features of the application.

The main program is contained in project.py. This file contains the main function and the main application functions. The main function loads the saved expenses and continuously displays a menu until the user chooses to exit. The add_expense function allows the user to create a new expense and validates the date using the YYYY-MM-DD format. The show_expenses function displays all registered expenses. The delete_expense function allows the user to remove an expense by selecting its number. The show_total function calculates the total amount spent. Finally, the search_category function allows the user to find expenses by category.

The expense.py file contains the Expense class. This class represents an individual expense and stores the category, amount, date, and description. The amount is converted to a floating-point number and validated to ensure that it is numeric and not negative. The class also includes a __str__ method that provides a readable representation of an expense.

The storage.py file handles data persistence. Expenses are saved to a JSON file called expenses.json. This allows users to close the application and later reopen it without losing previously stored expenses. When the application starts, the saved expenses are loaded from the JSON file.

The test_project.py file contains automated tests written with pytest. The tests verify important functions from project.py, including the calculation of the total amount spent, searching expenses by category, and deleting expenses. The tests also verify that the Expense class correctly handles valid and invalid amounts.

The requirements.txt file lists the external Python library required by the project. This project uses pytest for automated testing.

One important design decision was to separate the project into multiple files. The main application logic is located in project.py, the Expense class is located in expense.py, and data storage is handled by storage.py. This separation makes the project easier to understand, maintain, and test.

Another design decision was to use JSON for storage instead of a database. JSON is simple, readable, and does not require external database software. This was appropriate for the size and purpose of this project.

The application also demonstrates several Python concepts, including functions, classes, exception handling, file handling, JSON data, lists, loops, conditionals, modules, and automated testing.

To run the application, use:

python project.py

To install the required dependency, use:

pip install -r requirements.txt

To run the automated tests, use:

pytest
