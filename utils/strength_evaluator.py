# utils/strength_evaluator.py

def evaluate_strength(password: str) -> tuple[int, str]:
    """Evaluate password strength and return a score (0-100) and a label.

    Scoring criteria:
    - Base score: length * 1.5
    - +20 for each character set used (uppercase, lowercase, numbers, symbols)
    - Cap at 100
    """
    length = len(password)
    score = int(length * 1.5)
    # Detect character sets
    has_upper = any(c.isupper() for c in password)
    has_lower = any(c.islower() for c in password)
    has_digit = any(c.isdigit() for c in password)
    has_symbol = any(c in "!@#$%^&*" for c in password)
    for flag in (has_upper, has_lower, has_digit, has_symbol):
        if flag:
            score += 20
    if score > 100:
        score = 100
    # Determine label
    if score <= 30:
        label = "Weak"
    elif score <= 55:
        label = "Medium"
    elif score <= 80:
        label = "Strong"
    else:
        label = "Very Strong"
    return score, label
