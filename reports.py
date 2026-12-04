from config import (HEADER_WIDTH, REQUIRED_FIELDS)
from calculations import (
    calculate_category_totals,
    calculate_total_expenses,
    calculate_balance,
    calculate_total_income,
    get_highest_expense_category
)


# REPORTING AND APPLICATION INTEGRATION
# Format one transaction


def display_transaction(transaction: dict) -> None:
    """
    Format and display one transaction.
    Args:
        transaction (dict): A single transaction dictionary.
    Returns:
        None: Prints the formatted transaction details.
    """
    # unpacking the dictionary
    transaction_id = transaction['id']
    transaction_type = transaction['type'].upper()
    transaction_amount = transaction['amount']
    transaction_date = transaction['date']
    transaction_category = transaction['category'].capitalize()
    transaction_description = transaction['description']

    # Display the transaction neatly
    print(f"""
{'='*HEADER_WIDTH}
{'TRANSACTION DETAILS':^{HEADER_WIDTH}}
{'='*HEADER_WIDTH}
Transaction ID : {transaction_id}
Date           : {transaction_date}
Type           : {transaction_type}
Category       : {transaction_category}
Description    : {transaction_description}
Amount         : TZS {transaction_amount:,}
{'='*HEADER_WIDTH}
""")

# Format and display all transactions


def display_transactions(transaction_list: list[dict]) -> None:
    """
    Format and display all transactions
    Args:
        transaction_list (list[dict]) : A list of all transactions
    Returns:
        None: Print formatted all transaction details
    """
    print(f"""
{'='*HEADER_WIDTH}
{'ALL TRANSACTIONS':^{HEADER_WIDTH}}
{'='*HEADER_WIDTH}
""")

    # If there is not transaction display the error message
    if not transaction_list:
        print(
            f'There is not transactions. Please add some transactions and view again!\n\n{'='*HEADER_WIDTH}')
        return

    # print the transaction header
    header = f"{'ID':<4}{'DATE':<11}{'TYPE':<9}{'CATEGORY':<11}{'AMOUNT':>15}\n{'-'*HEADER_WIDTH}"
    print(header)

    # Print all transactions in a format
    for transaction in transaction_list:
        transaction_id = transaction['id']
        transaction_type = transaction['type'].upper()
        transaction_amount = transaction['amount']
        transaction_date = transaction['date']
        transaction_category = transaction['category'].capitalize()
        format_amount = f'{transaction_amount:,}'
        print(f"{transaction_id:<4}{transaction_date:<11}{transaction_type:<9}{transaction_category:<11}{format_amount:>15}")

    total_transactions = len(transaction_list)

    # Print the footer
    print(f"""{'-'*HEADER_WIDTH}
Total transactions: {total_transactions}

{'='*HEADER_WIDTH}
""")

# Format and display all financial summary


def display_financial_summary(transaction_list: list[dict]) -> None:
    """
    Format and display all financial summary
    Args:
        transaction_list (list[dict]) : A list of all transactions
    Returns:
        None: Print formatted all financial details
    """
    print(f"""
{'='*HEADER_WIDTH}
{'FINANCIAL SUMMARY':^{HEADER_WIDTH}}
{'='*HEADER_WIDTH}
""")

    total_income = calculate_total_income(transaction_list)
    total_expenses = calculate_total_expenses(transaction_list)
    current_balance = calculate_balance(transaction_list)

    print(f"""
{'Total Income':<19}: TZS {total_income:>9,}
{'Total Expenses':<19}: TZS {total_expenses:>9,}
{'-'*HEADER_WIDTH}
{'Current Balance':<19}: TZS {current_balance:>9,}

{'='*HEADER_WIDTH}
""")

# format and display expense analysis


def display_expense_analysis(transaction_list: list[dict]) -> None:
    """
    Format and display all expense analysis
    Args:
        transaction_list (list[dict]) : A list of all transactions
    Returns:
        None: Print formatted expense analysis
    """
    print(f"""
{'='*HEADER_WIDTH}
{'EXPENSE ANALYSIS':^{HEADER_WIDTH}}
{'='*HEADER_WIDTH}
""")

    total_expenses = calculate_total_expenses(transaction_list)
    total_category_expenses = calculate_category_totals(transaction_list)
    highest_category_expenses = get_highest_expense_category(transaction_list)

    # If there is not transaction display the error message
    if not total_category_expenses or not highest_category_expenses:
        print(
            f'No expenses transactions found.\nPlease record an expense to view expense analysis.\n\n{'='*HEADER_WIDTH}')
        return

    print('EXPENSE BY CATEGORY\n')
    print(f"{'Category':<19}{'Amount (TZS)':>10}\n{'-'*HEADER_WIDTH}")
    for category, amount in total_category_expenses.items():
        print(f"{category.capitalize():<19}{amount:>10,}")

    print(f"""{'-'*HEADER_WIDTH}
{'Total Expenses':<19}{total_expenses:>10,}

HIGHEST EXPENSE CATEGORY
""")
    for category, amount in highest_category_expenses.items():
        print(f"{category.capitalize():<19}{amount:>10,}")

    print(f"\n{'='*HEADER_WIDTH}")

# display error transactions


def display_validation_errors(errors: list) -> None:
    """
    Format and display error for the invalid transactions
    Args:
        errors (list): A list of all error
    Returns:
        None: Print formatted
    """
    print(f"""{'='*HEADER_WIDTH}
{'DATA VALIDATION FAILED':^{HEADER_WIDTH}}
{'='*HEADER_WIDTH}

{'Record':<9} {'Transaction ID':<16} {'Field':<14} {'Error'}
""")
    for error in errors:
        transaction_id = error['transaction_id']
        field = error['field']
        error_ = error['error']
        index = error['record_index']

        # Handle missing transaction IDs
        transaction_id = (
            str(transaction_id) if transaction_id is not None else 'N/A'
        )

        print(f"{index:<9} {transaction_id:<16} {field:<14}{error_}")

    print(f"""
{'='*HEADER_WIDTH}
""")


# display invalid transaction
def display_invalid_transaction(selected_invalid_transaction: dict) -> None:
    """
    Format and display invalid transaction(s) in a table, supporting positive IDs,
    negative/zero IDs, missing fields, and non-dict records ('N/A').
    Args:
        selected_invalid_transaction (dict): A dictionary of the selected invalid transaction, record index and its corresponding ID
    Returns:
        None: Format and display invalid transaction 
    """

    matching_transactions = selected_invalid_transaction['transaction']
    transaction_errors = selected_invalid_transaction['errors']
    transaction_id = selected_invalid_transaction['id']
    label = 'N/A' if transaction_id is None else transaction_id
    # safely return if no transaction matched the ID
    if not matching_transactions:
        print(f"""
No invalid transaction found in ID: {label}
{'='*HEADER_WIDTH}
""")
        return

    # map errors by field name so we can look up the problem for each row
    error_by_field = {error['field']: error['error']
                      for error in transaction_errors}

    print(f"""
{'='*HEADER_WIDTH}
{'INVALID TRANSACTION':^{HEADER_WIDTH}}
{f'TRANSACTION #{label}':^{HEADER_WIDTH}}
{'='*HEADER_WIDTH}

{'Field':<15} {'Current value':<18} {'Problem'}
""")

    # loop through matching transactions
    for transaction in matching_transactions:

        # handle non dictionary records
        if not isinstance(transaction, dict):
            problem = error_by_field.get(
                'transaction', f'Expected a dict, received {type(transaction).__name__}')
            print(f"""{'Record':<15} {repr(transaction):<18} {problem}""")
            continue

        for field in REQUIRED_FIELDS:
            # use repr() make empty space and string clearly visible
            current_value = (
                repr(transaction[field])
                if field in transaction
                else '<MISSING>')

            # Get the problem  from error_by_field object
            problem = error_by_field.get(field, 'OK')
            print(f"""{field:<15} {current_value:<18} {problem}""")
    print(f"\n{'='*HEADER_WIDTH}")

# display replacement summary
def display_replacement_summary(transaction_dictionary: dict) -> None:
    """Display the replacement summary"""

    transaction_type = transaction_dictionary['type']
    amount = transaction_dictionary['amount']
    category = transaction_dictionary['category']
    description = transaction_dictionary['description']
    date = transaction_dictionary['date']
    transaction_id = transaction_dictionary['id']

    print(f"""
{'='*HEADER_WIDTH}
{'REPLACEMENT SUMMARY':^{HEADER_WIDTH}}    
{'='*HEADER_WIDTH}
Transaction type: {transaction_type}
Amount          : {amount:,}
Category        : {category}
Description     : {description}
Date            : {date}
Transaction ID  : {transaction_id}
{'='*HEADER_WIDTH}
""")
