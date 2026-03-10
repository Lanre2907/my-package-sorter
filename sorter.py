def sort(width, height, length, mass):
    """Return the stack name for a package based on size and weight rules."""
    volume = width * height * length

    bulky = (volume >= 1_000_000) or (max(width, height, length) >= 150)
    heavy = mass >= 20

    if bulky and heavy:
        return "REJECTED"
    if bulky or heavy:
        return "SPECIAL"
    return "STANDARD"