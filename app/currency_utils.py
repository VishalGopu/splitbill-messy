import re
from decimal import Decimal, InvalidOperation


MONEY_RE = re.compile(r"^[0-9]{1,15}\.[0-9]{2}$")


def parse_money(value):
    if not isinstance(value, str) or not MONEY_RE.fullmatch(value):
        raise ValueError("amount")
    try:
        amount = Decimal(value)
    except InvalidOperation:
        raise ValueError("amount")
    if amount <= 0:
        raise ValueError("amount")
    return amount


def money_to_paise(value):
    amount = value if isinstance(value, Decimal) else parse_money(value)
    return int(amount * 100)


def paise_to_money(paise):
    return f"{paise // 100}.{paise % 100:02d}"


def to_float(value):
    return float(parse_money(value))


def round_rupees(value):
    return float(parse_money(str(value)))


def as_money(value):
    if isinstance(value, int):
        return paise_to_money(value)
    if isinstance(value, str):
        return paise_to_money(money_to_paise(value))
    return paise_to_money(int(value * 100))
