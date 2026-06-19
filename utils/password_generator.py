# utils/password_generator.py

import secrets
import string


def _build_charset(include_upper: bool, include_lower: bool, include_numbers: bool, include_symbols: bool) -> str:
    charset = ""
    if include_upper:
        charset += string.ascii_uppercase
    if include_lower:
        charset += string.ascii_lowercase
    if include_numbers:
        charset += string.digits
    if include_symbols:
        charset += "!@#$%^&*"
    return charset


def generate_password(length: int, include_upper: bool, include_lower: bool, include_numbers: bool, include_symbols: bool, base_text: str = "") -> str:
    """Generate a cryptographically secure random password.

    Args:
        length (int): Desired password length (validated elsewhere).
        include_upper (bool): Include uppercase letters.
        include_lower (bool): Include lowercase letters.
        include_numbers (bool): Include digits.
        include_symbols (bool): Include special symbols.
        base_text (str, optional): User-provided base text to embed in the password.

    Returns:
        str: Generated password.
    """
    if length < len(base_text):
        raise ValueError("Length must be at least as long as base text")
    charset = _build_charset(include_upper, include_lower, include_numbers, include_symbols)
    if not charset:
        raise ValueError("At least one character set must be selected")
    # Determine how many random characters needed
    random_len = length - len(base_text)
    random_part = "".join(secrets.choice(charset) for _ in range(random_len))
    # Combine base text and random part, then shuffle to enhance randomness
    combined = list(base_text + random_part)
    secrets.SystemRandom().shuffle(combined)
    return "".join(combined)
