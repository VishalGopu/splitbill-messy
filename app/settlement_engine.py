from app.currency_utils import as_money
from app.ledger import net_balances, split_shares

__all__ = ["balances_for", "settle", "split_shares"]


def balances_for(expenses, members):
    filled = [
        {**expense, "participants": expense["participants"] or list(members)}
        for expense in expenses
    ]
    net = net_balances(filled)
    return {member: net.get(member, 0) for member in members}


def settle(expenses, members):
    balances = balances_for(expenses, members)
    debtors = [[name, -balances[name]] for name in members if balances[name] < 0]
    creditors = [[name, balances[name]] for name in members if balances[name] > 0]
    transfers = []
    i = j = 0
    while i < len(debtors) and j < len(creditors):
        debtor, owed = debtors[i]
        creditor, due = creditors[j]
        paid = min(owed, due)
        transfers.append({"from": debtor, "to": creditor, "amount": as_money(paid)})
        debtors[i][1] -= paid
        creditors[j][1] -= paid
        i += debtors[i][1] == 0
        j += creditors[j][1] == 0
    return transfers
