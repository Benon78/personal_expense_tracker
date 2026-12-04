from config import (
    INCOME_CATEGORIES,
    EXPENSE_CATEGORIES,
    HEADER_WIDTH
)
from validation import (
    get_valid_category,
    get_description,
    get_positive_amount,
    get_transaction_date,
    get_valid_transaction_type,
    get_valid_confirmation
)

from reports import display_replacement_summary


# Generate transaction ID
def generate_transaction_id(transaction_list: list[object]) -> int:
    """
    Generate the next available unique transaction ID.

    Args:
        transaction_list: Existing transaction records, including potentially malformed records.

    Returns:
        int: The next available positive transaction ID.
    """
    existing_ids = {
        transaction['id']
        for transaction in transaction_list
        if(
            isinstance(transaction, dict)
            and isinstance(transaction.get('id'), int)
            and not isinstance(transaction.get('id'), bool)
            and transaction['id'] > 0
        )
    }

    new_id = 1
    while new_id in existing_ids:
        new_id += 1
    return new_id

# Construct transaction dictionary


def create_transaction(transaction_id: int,
                       transaction_type: str,
                       transaction_amount: int,
                       transaction_category: str,
                       transaction_description: str,
                       transaction_date: str) -> dict:
    """Construct transaction dictionary"""
    transaction = {
        "id": transaction_id,
        "type": transaction_type,
        "amount": transaction_amount,
        "category": transaction_category,
        "description": transaction_description,
        "date": transaction_date
    }

    return transaction

# Transaction details collection process


def collect_transaction_details(transaction_list: list[dict],transaction_type: str | None = None) -> dict:
    """
    Handles the CLI interface and collects validated transaction details
    """
    if not transaction_type:
        transaction_type = get_valid_transaction_type()
    
    # request the transaction amount
    transaction_amount = get_positive_amount()

    # load category
    categories = INCOME_CATEGORIES if transaction_type == 'income' else EXPENSE_CATEGORIES

    print('\nSelect category:')
    for index, category in enumerate(categories, 1):
        print(f"{index}. {category}")

    # get valid transaction category
    transaction_category = get_valid_category(categories)

    # get transaction description
    transaction_description = get_description()

    # get valid transaction date
    transaction_date = get_transaction_date()

    # get the transaction unique ID
    transaction_id = generate_transaction_id(transaction_list)

    # create the transaction dictionary
    transaction_dictionary = create_transaction(
        transaction_id=transaction_id,
        transaction_type=transaction_type,
        transaction_amount=transaction_amount,
        transaction_category=transaction_category,
        transaction_description=transaction_description,
        transaction_date=transaction_date
    )
    return transaction_dictionary

# Transaction creation process


def add_transaction(transaction_list: list[dict], transaction_selected: int) -> None:
    """
    This is the function that create the transaction process. Income and expense share much of the same processing logic:
        - Determine transaction type.
        - Select the appropriate category list
        - Validate the amount.
        - Validate category.
        - Collect description and date.
        - Generate an ID.
        - Create a dictionary.
        - Append it to the transaction list.
    """
    transaction_types = {
        1: 'income',
        2: 'expense'
    }

    transaction_type = transaction_types[transaction_selected]

    # Print the Transaction header
    print(f"""
{'='*HEADER_WIDTH}
{f'ADD {transaction_type.upper()}':^50}
{'='*HEADER_WIDTH}
""")

    transaction_dictionary = collect_transaction_details(
        transaction_list=transaction_list, transaction_type=transaction_type)

    transaction_id = transaction_dictionary['id']
    transaction_amount = transaction_dictionary['amount']
    transaction_category = transaction_dictionary['category']

    # Append transaction to transaction list
    transaction_list.append(transaction_dictionary)

    print(f"""
{'-'*HEADER_WIDTH}
{transaction_type.capitalize()} recorded successfully!

Transaction ID: {transaction_id}
Amount: TZS {transaction_amount:,}
Category: {transaction_category.capitalize()}

{'='*HEADER_WIDTH}
""")


def replace_malformed_record(transaction_list: list[object], record_index: int) -> list[object] | None:
    """
    Replace the malformed record and return the updated list. This function will not save the transaction to JSON file directly
    Args:
        transaction_list (list[object]): A list of all transactions
        record_index (int): An original index of the transaction
    Returns:
        list[object] | None: Updated transaction list, or None if replacement cannot proceed.
    """
    if not transaction_list:
        print('There are not transactions, please record some transaction!')
        return

    if record_index <= 0 or record_index > len(transaction_list):
        print(
            f'The record index should not be zero, negative number or greater than {len(transaction_list)}')
        return

    transaction_types = {
        1: 'income',
        2: 'expense'
    }
    current_value = transaction_list[record_index - 1]

    print(f"""
{'='*HEADER_WIDTH}
{'REPLACE MALFORMED RECORD':^{HEADER_WIDTH}}
{'='*HEADER_WIDTH}
Record number: {record_index}
Current value : {repr(current_value)}

Enter replacement transaction details:
Transaction type:
""")

    for index, transaction_type in transaction_types.items():
        print(f"{index}. {transaction_type}")

    selected_transaction_type = get_valid_transaction_type()
    selected_type = transaction_types[selected_transaction_type]
    transaction_dictionary = collect_transaction_details(
        transaction_list=transaction_list, transaction_type=selected_type)

    display_replacement_summary(transaction_dictionary)
    
    confirmation = get_valid_confirmation()

    if confirmation == 'y':
        transaction_list[record_index - 1] = transaction_dictionary
        print('Record replaced successfully!')
        print(f"{'='*HEADER_WIDTH}")
        return transaction_list

    print('Record replacement canceled!')
    print(f"{'='*HEADER_WIDTH}")
    return transaction_list


def delete_malformed_record(transaction_list: list[object], record_index: int) -> list[object] | None:
    """
    Delete the malformed record and return the updated list. This function will not save the transaction to JSON file directly
    Args:
        transaction_list (list[object]): A list of all transactions
        record_index (int): An original index of the transaction
    Returns:
        list[object] | None: Updated transaction list, or None if deletion cannot proceed.
    """

    if not transaction_list:
        print('There are not transactions, please record some transaction!')
        return

    if record_index <= 0 or record_index > len(transaction_list):
        print(
            f'The record index should not be zero, negative number or greater than {len(transaction_list)}')
        return

    transaction_list.pop(record_index - 1)
    print(f"""
Transaction deleted successfully!
{'='*HEADER_WIDTH}
""")
    return transaction_list

def update_transaction_field(
    transaction_list: list[object],
    record_index: int,
    field: str,
    corrected_value: object
) -> list[object] | None:
    
    if not transaction_list:
        print('There are not transactions, please record some transaction!')
        return

    if record_index <= 0 or record_index > len(transaction_list):
        print(
            f'The record index should not be zero, negative number or greater than {len(transaction_list)}')
        return

    transaction = transaction_list[record_index - 1]
    transaction[field] = corrected_value

    return transaction_list


