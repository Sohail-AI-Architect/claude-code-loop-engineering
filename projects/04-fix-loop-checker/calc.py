def average(numbers: list[float]) -> float:
    """Calculate the average of a list of numbers."""
    if not numbers:
        raise ValueError("Cannot compute average of an empty list")

    # Bug: dividing by len(numbers) - 1 instead of len(numbers)
    return sum(numbers) / (len(numbers) - 1)
