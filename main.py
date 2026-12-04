import json
from config import HEADER_WIDTH
from validation import (
    get_menu_choice,
    validate_transaction_list,
    get_invalid_field_selector,
    select_invalid_transaction,
    get_malformed_record_action,
    get_corrected_field_value
)
from transactions import (
    add_transaction,
    delete_malformed_record,
    replace_malformed_record,
    update_transaction_field

)
from reports import (
    display_expense_analysis,
    display_financial_summary,
    display_transactions,
    display_validation_errors,
    display_invalid_transaction
)
from json_handler import (load_transactions, save_transactions)


# PARENT RECOVERY CONTROLLER
def handle_transaction_recovery(
        transaction_list: list[object],
        selected_invalid_transaction: dict
) -> tuple[list[object], bool]:
    """Coordinate recovery of invalid transaction records."""

    matching_transactions = selected_invalid_transaction['transaction']
    transaction_errors = selected_invalid_transaction['errors']
    transaction_record_index = selected_invalid_transaction['record_index']

    transaction_id = selected_invalid_transaction['id']
    label = 'N/A' if transaction_id is None else transaction_id

    # safely return if no transaction matched the ID
    if not matching_transactions:
        print(f"""
No invalid transaction found in ID: {label}
{'='*HEADER_WIDTH}
""")
        return transaction_list, False

    # selected the transaction at index zero because the structure allow to have only one transaction form the selected invalid transaction.
    selected_transaction = matching_transactions[0]
    error_by_field = {
        error['field']: error['error']
        for error in transaction_errors
    }

    if isinstance(selected_transaction, dict):
        # Normal field-level correction
        selected_invalid_field = get_invalid_field_selector(
            list(error_by_field.keys()))

        if selected_invalid_field is None:
            return transaction_list, False

        corrected_valid_field = get_corrected_field_value(
            field=selected_invalid_field,
            transaction=selected_transaction,
            transaction_list=transaction_list
        )

        updated_transaction_list = update_transaction_field(
            transaction_list=transaction_list, record_index=transaction_record_index, corrected_value=corrected_valid_field, field=selected_invalid_field)

        if updated_transaction_list is not None:
            transaction_list = updated_transaction_list
        else:
            return transaction_list, False

        return transaction_list, True

    else:
        # Whole-record recovery
        current_value = transaction_list[transaction_record_index - 1]

        print(f"""
{'='*HEADER_WIDTH}
{'MALFORMED TRANSACTION':^{HEADER_WIDTH}}
{f'RECORD #{transaction_record_index}':^{HEADER_WIDTH}}
{'='*HEADER_WIDTH}

Current value: {repr(current_value)}
Data type    : {type(current_value).__name__}

Problem:
{error_by_field['transaction']}

This record does not contain the required 
transaction fields and cannot be corrected 
individually.

SELECT RECOVERY ACTION
{'-'*HEADER_WIDTH}

1. Replace entire record
2. Delete malformed record
0. Cancel and return
""")
        selected_recovery_action = get_malformed_record_action()

        if selected_recovery_action == 1:
            updated_transaction_list = replace_malformed_record(
                transaction_list=transaction_list, record_index=transaction_record_index)
            if updated_transaction_list is not None:
                transaction_list = updated_transaction_list
            else:
                return transaction_list, False
        elif selected_recovery_action == 2:
            updated_transaction_list = delete_malformed_record(
                transaction_list=transaction_list, record_index=transaction_record_index)
            if updated_transaction_list is not None:
                transaction_list = updated_transaction_list
            else:
                return transaction_list, False
        elif selected_recovery_action is None:
            return transaction_list, False

        return transaction_list, True


def handle_invalid_transactions(
    transaction_list: list[object]
) -> tuple[list[object], bool]:
    """Coordinate validation and recovery until the dataset is valid."""
    while True:
        validation_results = validate_transaction_list(transaction_list)

        errors = validation_results['errors']
        invalid_records = validation_results['invalid_records']

        if not errors:
            # Dataset is valid; leave the loop
            return transaction_list, True

        display_validation_errors(errors)

        selected_invalid_transaction = select_invalid_transaction(
            invalid_records=invalid_records,
            errors=errors
        )

        display_invalid_transaction(selected_invalid_transaction)

        # Coordinate recovery of the selected invalid transaction
        updated_transaction_list, recovery_completed = handle_transaction_recovery(
            transaction_list=transaction_list,
            selected_invalid_transaction=selected_invalid_transaction)

        if not recovery_completed:
            return transaction_list, False
        transaction_list = updated_transaction_list


# MAIN APPLICATION FUNCTION


def main() -> None:
    """
    Control the entire application
     - Initialize the transaction list
     - Display the menu
     - Receive user selection
     - Call the appropriate function
     - Repeat until the user exits
    """

    try:
        # Store all the transactions
        transaction_list: list[object] = load_transactions()

        # Print the header of the application
        print(f"""
{'='*HEADER_WIDTH}
{'PERSONAL EXPENSE TRACKER':^{HEADER_WIDTH}}
{'Currency: TZS':^{HEADER_WIDTH}}
{'='*HEADER_WIDTH}
""")
        transaction_list, recovery_completed = handle_invalid_transactions(transaction_list=transaction_list)

        if recovery_completed:
            save_transactions(transaction_list)
            while True:
                choice = get_menu_choice()
                if choice in (1, 2):
                    add_transaction(transaction_list, choice)
                    save_transactions(transaction_list)
                elif choice == 3:
                    display_transactions(transaction_list)
                elif choice == 4:
                    display_financial_summary(transaction_list)
                elif choice == 5:
                    display_expense_analysis(transaction_list)
                elif choice == 6:
                    print(f"""
Goodbye, see you again!
{'='*HEADER_WIDTH}
""")
                    break
        else:
            print(f"""
Goodbye, see you again!
{'='*HEADER_WIDTH}
""")
    except json.JSONDecodeError:
        print('\nThe file is empty or contains invalid JSON format.\n')
    except ValueError as e:
        print(e)
    except OSError as e:
        print(f'\nUnexpected file system error: {e}\n')
    except KeyboardInterrupt:
        print('\nPersonal expense tracker interrupted by the user.\n')


if __name__ == "__main__":
    main()
