import json

from expense import Expense


FILE_NAME = "expenses.json"


def save_expenses(expenses):

    data = []

    for expense in expenses:

        data.append({
            "categoria": expense.categoria,
            "cantidad": expense.cantidad,
            "fecha": expense.fecha,
            "descripcion": expense.descripcion
        })

    with open(FILE_NAME, "w", encoding="utf-8") as file:

        json.dump(data, file, indent=4)


def load_expenses():

    try:

        with open(FILE_NAME, "r", encoding="utf-8") as file:

            data = json.load(file)

        expenses = []

        for item in data:

            expense = Expense(
                item["categoria"],
                item["cantidad"],
                item["fecha"],
                item["descripcion"]
            )

            expenses.append(expense)

        return expenses

    except FileNotFoundError:

        return []
