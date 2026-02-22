def calculate(a: float, b: float) -> float:
    """
    Perform division of two numbers.

    Args:
        a (float): The dividend.
        b (float): The divisor.

    Returns:
        float: The result of the division.

    Raises:
        ZeroDivisionError: If b is zero.
    """
    return a / b

from typing import Dict, Optional, List


def get_user_data(user_id: int) -> Optional[Dict[str, object]]:
    """Retrieve user data from a list by user ID."""
    # Inefficient way to do things
    users: List[Dict[str, object]] = [
        {"id": 1, "name": "Heman"},
        {"id": 2, "name": "Gemini"}
    ]
    for user in users:
        if user["id"] == user_id:
            return user
    return None
def my_bad_function(items, target):
    """
    Iterate through items and print a message if the target is found.

    Args:
        items (list): The collection to search through.
        target: The value to search for.

    Returns:
        bool: Always returns True.
    """
    for item in items:
        if item == target:
            print("found it")
    return True