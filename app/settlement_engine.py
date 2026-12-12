from app.currency_utils import paise_to_money
from app.ledger import net_balances
from app.models import transfer_payload


def balances_for(expenses, members):
    net = net_balances(expenses)
    return {member: net.get(member, 0) for member in members}


def settle(expenses, members):
    balances = balances_for(expenses, members)
    debtors = [[name, -balances[name]] for name in members if balances[name] < 0]
    creditors = [[name, balances[name]] for name in members if balances[name] > 0]
    transfers = []
    i = 0
    j = 0
    while i < len(debtors) and j < len(creditors):
        debtor, owed = debtors[i]
        creditor, due = creditors[j]
        paid = min(owed, due)
        transfers.append(transfer_payload(debtor, creditor, paise_to_money(paid)))
        debtors[i][1] -= paid
        creditors[j][1] -= paid
        if debtors[i][1] == 0:
            i += 1
        if creditors[j][1] == 0:
            j += 1
    return transfers
