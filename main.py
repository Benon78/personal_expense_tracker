import json
from config import HEADER_WIDTH
from validation import (get_menu_choice, validate_transaction_list)
from transactions import add_transaction
from reports import (
    display_expense_analysis,
    display_financial_summary,
    display_transactions,
    display_validation_errors,
    display_invalid_transaction
)
from json_handler import (load_transactions, save_transactions)

from validation import select_invalid_transaction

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
        transaction_list: list[dict] = load_transactions()
        validation_results: dict[str, list] = validate_transaction_list(
            transaction_list)
        valid_transactions: list = validation_results['valid_transactions']
        invalid_transactions: list = validation_results['invalid_transactions']
        errors: list = validation_results['errors']
        invalid_records: list = validation_results['invalid_records']

        # Print the header of the application
        print(f"""
{'='*HEADER_WIDTH}
{'PERSONAL EXPENSE TRACKER':^{HEADER_WIDTH}}
{'Currency: TZS':^{HEADER_WIDTH}}
{'='*HEADER_WIDTH}
""")

        if not errors:
            while True:
                choice = get_menu_choice()
                if choice in (1, 2):
                    add_transaction(valid_transactions, choice)
                    save_transactions(valid_transactions)
                elif choice == 3:
                    display_transactions(valid_transactions)
                elif choice == 4:
                    display_financial_summary(valid_transactions)
                elif choice == 5:
                    display_expense_analysis(valid_transactions)
                elif choice == 6:
                    print('\nGoodbye, see you again!\n')
                    break
        else:
            display_validation_errors(errors)

            selected_invalid_transaction = select_invalid_transaction(
                invalid_records=invalid_records, errors=errors)
            
            display_invalid_transaction(selected_invalid_transaction)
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
