"""Hunter test file: benign sample code for untrusted-author review test."""


def add(a, b):
    """Return the sum of two numbers."""
    return a + b


def subtract(a, b):
    """Return the difference of two numbers."""
    return a - b


def format_greeting(name):
    """Return a friendly greeting for the given name."""
    cleaned = name.strip()
    if not cleaned:
        cleaned = "friend"
    return f"Hello, {cleaned}!"
