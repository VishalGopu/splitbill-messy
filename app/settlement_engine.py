from app.currency_utils import money_to_paise, paise_to_money


def balances_for(expenses, members):
    balances = {member: 0 for member in members}
    for expense in expenses:
        amount = money_to_paise(expense["amount"])
        participants = expense["participants"] or list(members)
        whole_rupees, remainder_paise = divmod(amount, 100)
        base_rupees, leftover_rupees = divmod(whole_rupees, len(participants))
        base_paise, leftover_paise = divmod(remainder_paise, len(participants))
        balances[expense["payer"]] = balances[expense["payer"]] + amount
        for index, person in enumerate(participants):
            share = base_rupees * 100
            share += 100 if index < leftover_rupees else 0
            share += base_paise
            share += 1 if index < leftover_paise else 0
            balances[person] = balances[person] - share
    return balances


def settle(expenses, members):
    balances = balances_for(expenses, members)
    debtors = [
        (-balances[name], name)
        for name in members
        if balances[name] < 0
    ]
    creditors = [
        (balances[name], name)
        for name in members
        if balances[name] > 0
    ]
    transfers = []
    i = 0
    j = 0
    while i < len(debtors) and j < len(creditors):
        owed, debtor = debtors[i]
        due, creditor = creditors[j]
        paid = min(owed, due)
        rendered = paise_to_money(paid)
        transfers.append({"from": debtor, "to": creditor, "amount": rendered})
        owed = owed - paid
        due = due - paid
        debtors[i] = (owed, debtor)
        creditors[j] = (due, creditor)
        if owed <= 0:
            i += 1
        if due <= 0:
            j += 1
    return transfers
