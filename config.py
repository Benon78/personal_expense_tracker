# constant values
INCOME_CATEGORIES: list[str] = [
    'salary',
    'business',
    'allowance',
    'investment',
    'others'
]

EXPENSE_CATEGORIES: list[str] = [
    'food',
    'transportation',
    'rent',
    'utilities',
    'health',
    'education',
    'shopping',
    'entertainment',
    'others'
]

HEADER_WIDTH = 50

SCHEMA = {
    'id': int,
    'type': str,
    'amount': int,
    'category': str,
    'description': str,
    'date': str
}

REQUIRED_FIELDS = (
    "id",
    "type",
    "amount",
    "category",
    "description",
    "date"
)
