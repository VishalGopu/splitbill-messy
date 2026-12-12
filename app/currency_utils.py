import re

PAISE = 100
AMOUNT_RE = re.compile(r"[0-9]{1,15}\.[0-9]{2}")


def parse_paise(value):
    """Turn an amount such as "100.00" into integer paise. Raise ValueError if bad."""
    if not isinstance(value, str) or not AMOUNT_RE.fullmatch(value):
        raise ValueError("amount")
    paise = int(value.replace(".", ""))
    if paise <= 0:
        raise ValueError("amount")
    return paise


def as_money(paise):
    return f"{paise // PAISE}.{paise % PAISE:02d}"
