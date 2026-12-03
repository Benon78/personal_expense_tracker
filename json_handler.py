from pathlib import Path
import json

# save transactions


def save_transactions(transaction_list: list[dict]) -> None:
    """Serialize the transaction list and save it to transactions.json file
    Args:
        transaction_list (list[dict]): A list of all transactions
    Returns:
        None: Serialize and save to JSON file
    """
    # get the data directory
    file_directory = Path(__file__).resolve().parent
    data_directory = file_directory.joinpath('data')

    # Create data directory if not exists
    data_directory.mkdir(parents=True, exist_ok=True)

    json_file = data_directory.joinpath('transactions.json')

    with json_file.open('w', encoding='utf-8') as file:
        # serialize the transaction to JSON strings
        json.dump(transaction_list, file, indent=4)


# Load transactions


def load_transactions() -> list[dict]:
    """Read the JSON file and returns its transaction list
    Returns:
        list[dict]: A list of all transactions
    """
    # find the file location
    json_file = Path(__file__).resolve().parent.joinpath(
        'data/transactions.json')

    # return empty list if file not exist
    if not json_file.is_file():
        return []

    try:
        with json_file.open('r', encoding='utf-8') as file:
            transaction_list = json.load(file)
            if not isinstance(transaction_list, list):
                raise ValueError(
                    f'Expected top-level list: The transaction file must contain a JSON list')

            return transaction_list
    except FileNotFoundError:
        return []
