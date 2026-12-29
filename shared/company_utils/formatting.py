""""Formatting helpers kept separate from calculation logic."""


def make_operation_summary(operation: str, a: float, b: float, result: float) -> str:
    """Create a readable summary of a mathematical operation."""
    return f"{a:g} {operation} {b:g} = {result:g}"
