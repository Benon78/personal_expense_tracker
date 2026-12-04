from datetime import datetime, date
from config import (
    HEADER_WIDTH,
    SCHEMA,
    REQUIRED_FIELDS,
    INCOME_CATEGORIES,
    EXPENSE_CATEGORIES)


# IMPLEMENT MENU, TRANSACTION INPUT AND VALIDATION FUNCTIONS

# display menu


def display_menu() -> None:
    """Display available operational menu"""
    print(f"""
MAIN MENU
\t1. Add Income
\t2. Add Expense
\t3. View Transactions
\t4. Financial Summary
\t5. Expenses Analysis
\t6. Exit

{'-'*HEADER_WIDTH}
""")

# Get user selection


def get_menu_choice() -> int:
    """
    Display the menu and get a valid menu selection
    Returns:
        int: A valid menu choice between 1 and 6
    """
    while True:
        display_menu()
        selection = input('Select an option: ')
        try:
            input_selection = int(selection)
            if 1 <= input_selection <= 6:
                return input_selection
            print('Invalid option. Please select a number between 1 and 6.')
        except ValueError:
            print('Invalid input. Please enter a whole number.')

# Validate the transaction amount


def get_positive_amount() -> int:
    """Get and validate the transaction amount from the user
    Returns:
        int : A valid positive transaction amount
    """
    while True:
        input_amount = input('Enter amount: ')
        try:
            amount = int(input_amount.replace(',', '').strip())
            if amount > 0:
                return amount
            print('Invalid amount. Please enter a number greater than zero.\n')
        except ValueError:
            print('Invalid input. Please enter a whole number without decimals.\n')

# Validate selected category


def get_valid_category(category_list: list[str]) -> str:
    """
    Validate the category for the transaction
    Args:
        category_list (list): Transaction category list
    Returns:
        category (str): A valid transaction category
    """
    while True:
        selected_option = input('\nSelect category option: ')
        try:
            category_selected = int(selected_option.strip())
            if 1 <= category_selected <= len(category_list):
                return category_list[category_selected - 1]

            print(
                f'Invalid category. Please enter a number between 1 and {len(category_list)}.\n')

        except ValueError:
            print('Invalid option. Please enter a whole number.\n')

# Collect transaction description


def get_description() -> str:
    """This function request the transaction description"""
    while True:
        description = input('\nEnter description: ').strip()
        if len(description) >= 5:
            return description
        print('The transaction description should have at least 5 characters.\n')


# Collect and validate date
def get_transaction_date() -> str:
    """
    Collect and validate a transaction date.
    """

    while True:
        typed_date = input(
            f"\nPress Enter to use today's date.\nEnter a date (YYYY-MM-DD): ").strip()

        # Use today's date when the user presses Enter.
        if not typed_date:
            return date.today().isoformat()

        try:
            # check if the input matches the format (YYY-MM-DD)
            parsed_date = datetime.strptime(typed_date, "%Y-%m-%d").date()
            return parsed_date.isoformat()
        except ValueError:
            print(
                'Invalid date format. Please enter a valid date in YYYY-MM-DD format.\n')


def validate_transaction_structure(transaction: dict) -> bool:
    """Validate the transaction structure"""

    if not isinstance(transaction, dict):
        return False

    return all(field in transaction
               for field in REQUIRED_FIELDS)


def validate_transaction_types(transaction: dict) -> bool:
    """Validate the date types of the transaction fields"""
    for field, expected_type in SCHEMA.items():
        if field not in transaction:
            return False

        value = transaction[field]

        # reject booleans because bool is a subclass of int
        if isinstance(value, bool) or not isinstance(value, expected_type):
            return False
    return True


def validate_transaction_values(transaction: dict) -> bool:
    """Validate the business-rule for the transaction values"""
    valid_types = {'income', 'expense'}

    # Id and amount must be positive
    if transaction['id'] <= 0 or transaction['amount'] <= 0:
        return False

    # check allowed transaction type
    if transaction['type'] not in valid_types:
        return False

    # ensure text fields are not empty of just space
    if not transaction['category'].strip() or not transaction['description'].strip():
        return False

    # validate the category belong to its type
    categories = INCOME_CATEGORIES if transaction['type'] == 'income' else EXPENSE_CATEGORIES
    if transaction['category'] not in categories:
        return False

    # validate the date in format YYYY-MM-DD
    try:
        parsed_date = datetime.strptime(transaction['date'], "%Y-%m-%d")
        if parsed_date.strftime("%Y-%m-%d") != transaction['date']:
            return False
    except ValueError:
        return False
    return True


def validate_duplicate_transaction_ids(transaction_list: list[dict]) -> bool:
    """validate duplicate transaction IDs."""
    id_set = set()

    for transaction in transaction_list:
        if not isinstance(transaction, dict) or 'id' not in transaction:
            continue
        if transaction['id'] in id_set:
            return False
        id_set.add(transaction['id'])
    return True


def _get_value_errors(transaction: dict, record_index: int) -> list:
    """Collect specific business-rule error messages for a type-valid transaction."""
    transaction_id = transaction['id']
    errors = []

    if transaction['id'] <= 0:
        errors.append({'record_index': record_index, 'transaction_id': transaction_id,
                      'field': 'id', 'error': 'ID must be greater than 0'})
    if transaction['amount'] <= 0:
        errors.append({'record_index': record_index, 'transaction_id': transaction_id,
                      'field': 'amount', 'error': 'Amount must be greater than 0'})
    if transaction['type'] not in {'income', 'expense'}:
        errors.append({'record_index': record_index,
                       'transaction_id': transaction_id, 'field': 'type',
                      'error': "Type must be 'income' or 'expense'"})
    if not transaction['category'].strip():
        errors.append({'record_index': record_index, 'transaction_id': transaction_id,
                      'field': 'category', 'error': 'Category cannot be empty'})
    else:
        categories = INCOME_CATEGORIES if transaction['type'] == 'income' else EXPENSE_CATEGORIES
        if transaction['type'] in {'income', 'expense'} and transaction['category'] not in categories:
            errors.append({
                'record_index': record_index,
                'transaction_id': transaction_id,
                'field': 'category',
                'error': f"Invalid category '{transaction['category']}' for type '{transaction['type']}'"
            })
    if not transaction['description'].strip():
        errors.append({'record_index': record_index, 'transaction_id': transaction_id,
                      'field': 'description', 'error': 'Description cannot be empty'})

    try:
        parsed_date = datetime.strptime(transaction['date'], "%Y-%m-%d")
        if parsed_date.strftime("%Y-%m-%d") != transaction['date']:
            raise ValueError('Date must strictly match YYYY-MM-DD')
    except ValueError:
        errors.append({'record_index': record_index,
                       'transaction_id': transaction_id,
                       'field': 'date',
                      'error': 'Date must strictly match YYYY-MM-DD'})

    return errors


def validate_transaction_list(transaction_list: list[dict]) -> dict[str, list]:
    """Validate the complete transaction dataset"""
    validation_result = {
        'valid_transactions': [],
        'invalid_transactions': [],
        'invalid_records': [],
        'errors': []
    }

    if not isinstance(transaction_list, list):
        validation_result['errors'].append({
            'record_index': None,
            'transaction_id': None,
            'field': 'transaction_list',
            'error': f'Expected a list, received {type(transaction_list).__name__}'
        })
        return validation_result

    seen_ids = set()

    # loop transaction and validate
    for record_index, transaction in enumerate(transaction_list, 1):
        # validate transaction structure
        if not validate_transaction_structure(transaction):
            validation_result['invalid_transactions'].append(transaction)
            validation_result['invalid_records'].append({
                'record_index': record_index,
                'transaction': transaction
            })
            if not isinstance(transaction, dict):
                validation_result['errors'].append({
                    'record_index': record_index,
                    'transaction_id': None,
                    'field': 'transaction',
                    'error': f'Expected a dict, received {type(transaction).__name__}'
                })
            else:
                for field in REQUIRED_FIELDS:
                    if field not in transaction:
                        validation_result['errors'].append({
                            'record_index': record_index,
                            'transaction_id': transaction.get('id'),
                            'field': field,
                            'error': f'Missing required field: {field}'
                        })
            continue

        # validate transaction data type
        if not validate_transaction_types(transaction):
            validation_result['invalid_transactions'].append(transaction)
            validation_result['invalid_records'].append({
                'record_index': record_index,
                'transaction': transaction
            })
            for schema_field, expected_type in SCHEMA.items():
                value = transaction[schema_field]
                if isinstance(value, bool) or not isinstance(value, expected_type):
                    validation_result['errors'].append({
                        'record_index': record_index,
                        'transaction_id': transaction.get('id'),
                        'field': schema_field,
                        'error': f'Expected {expected_type.__name__}, received {type(value).__name__}'
                    })
            continue

        # validate business-rule value
        if not validate_transaction_values(transaction):
            validation_result['invalid_transactions'].append(transaction)
            validation_result['invalid_records'].append({
                'record_index': record_index,
                'transaction': transaction
            })
            validation_result['errors'].extend(
                _get_value_errors(transaction, record_index))
            continue

        # validate duplicate transaction IDs
        transaction_id = transaction.get('id')
        if transaction_id in seen_ids:
            validation_result['invalid_transactions'].append(transaction)
            validation_result['invalid_records'].append({
                'record_index': record_index,
                'transaction': transaction
            })
            validation_result['errors'].append({
                'record_index': record_index,
                'transaction_id': transaction_id,
                'field': 'id',
                'error': f'Duplicate transaction ID: {transaction_id}'
            })
            continue

        seen_ids.add(transaction_id)
        validation_result['valid_transactions'].append(transaction)
    return validation_result


# validate the transaction record number
def get_invalid_transaction_selector(record_numbers: list[int]) -> int:
    """
    Prompt the user for an invalid transaction record number
    Returns:
        int: The integer record number
    """
    while True:
        selected = input(
            "\nSelect a record number: ").strip()
        try:
            selected_record = int(selected)
            if selected_record in record_numbers:
                return selected_record
            print(
                f'Invalid record. Choose a record number among {record_numbers}')
        except ValueError:
            print("Invalid input. Enter a whole number.")


# Return the selected invalid record and its associated errors
def select_invalid_transaction(invalid_records: list, errors: list) -> dict:
    """Return the selected invalid record and its associated errors"""

    if not invalid_records:
        raise ValueError('No invalid transactions available for selection')

    # Ensure the user sees each selectable number only once
    record_numbers = list(dict.fromkeys(
        record['record_index'] for record in invalid_records))
    selected_record_number = get_invalid_transaction_selector(record_numbers)

    selected_record = next(
        (
            record for record in invalid_records
            if record.get('record_index') == selected_record_number
        ), None)

    transaction = selected_record['transaction'] if selected_record is not None else None

    selected_transaction = [transaction]

    selected_transaction_errors = list(filter(lambda transaction_error: transaction_error.get(
        'record_index') == selected_record_number, errors))

    transaction_id = (transaction.get(
        'id') if isinstance(transaction, dict) else None)

    return {
        'id': transaction_id,
        'record_index': selected_record_number,
        'transaction': selected_transaction,
        'errors': selected_transaction_errors,
    }


def get_invalid_field_selector(invalid_fields: list[str]) -> str | None:
    """Prompt the user to select a field that needs correction"""
    print(f"""
SELECT FIELD TO CORRECT
{'-'*HEADER_WIDTH}
""")

    for index, field in enumerate(invalid_fields, 1):
        print(f'{index}. {field.capitalize()}')
    print(f'0. Cancel and return')

    while True:
        input_field_number = input('\nSelect a field: ').strip()
        try:
            selected_field_number = int(input_field_number)

            if selected_field_number == 0:
                return None
            if 1 <= selected_field_number <= len(invalid_fields):
                selected_field = invalid_fields[selected_field_number - 1]
                print(f'\nSelected field: {selected_field}')
                return selected_field

            if len(invalid_fields) == 1:
                print('Invalid field: Enter a number 1 or (0 to cancel.)')
            else:
                print(
                    f'Invalid field: Enter a number between 1 and {len(invalid_fields)} or (0 to cancel).')
        except ValueError:
            print("Invalid input. Enter a whole number.")


def get_malformed_record_action() -> int | None:
    """Get the user's recovery action for a malformed record."""
    while True:
        input_recovery_number = input('\nSelect a recovery action: ').strip()
        try:
            selected_recovery_number = int(input_recovery_number)

            if selected_recovery_number == 0:
                return None
            if selected_recovery_number in (1, 2):
                return selected_recovery_number

            print(
                f'Invalid recovery action: Enter a number between 1 and 2 or (0 to cancel).')
        except ValueError:
            print("Invalid input. Enter a whole number.")


def get_valid_transaction_type() -> int:
    """Validate the transaction type"""
    while True:
        input_selected = input('\nSelect transaction type: ').strip()
        try:
            selected_type = int(input_selected)
            if selected_type in (1, 2):
                return selected_type
            print(f"Invalid transaction type: Enter number 1 or 2.")
        except ValueError:
            print('Invalid input. Enter a whole number.')


def get_valid_confirmation() -> str:
    """Validate the confirmation from the user"""
    while True:
        confirmation_input = input(
            "\nConfirm replacement? (Y/N): ").strip().lower()

        if confirmation_input == 'y' or confirmation_input == 'n':
            return confirmation_input
        print('Invalid input. Enter (Y/N).')


def get_corrected_field_value(
        field: str,
        transaction: dict,
        transaction_list: list[object]
) -> object:
    """Collecting a valid replacement value based on the selected field"""

    if field == 'amount':
        # Collect and return a valid positive integer
        transaction_amount = get_positive_amount()
        return transaction_amount
    elif field == 'id':
        existing_ids = {
            record['id']
            for record in transaction_list
            if (
                isinstance(record, dict)
                and record is not transaction
                and isinstance(record.get('id'), int)
                and not isinstance(record.get('id'), bool)
                and record['id'] > 0
            )
        }

        new_id = 1
        while new_id in existing_ids:
            new_id += 1

        return new_id
    elif field == 'type':
        transaction_types = {
            1: 'income',
            2: 'expense'
        }
        for index, transaction_type in transaction_types.items():
            print(f"{index}. {transaction_type}")

        selected_transaction_type = get_valid_transaction_type()
        selected_type = transaction_types[selected_transaction_type]

        return selected_type
    elif field == 'category':
        # Collect a category valid for the transaction type
        # load category
        categories = INCOME_CATEGORIES if transaction['type'] == 'income' else EXPENSE_CATEGORIES

        print('\nSelect category:')
        for index, category in enumerate(categories, 1):
            print(f"{index}. {category}")

        transaction_category = get_valid_category(
            categories
        )
        return transaction_category

    elif field == 'description':
        # Collect a non-empty description
        transaction_description = get_description()
        return transaction_description

    elif field == 'date':
        # Collect a valid date in YYYY-MM-DD format
        transaction_date = get_transaction_date()
        return transaction_date
    else:
        raise ValueError(f"Unsupported field for correction: {field}")
