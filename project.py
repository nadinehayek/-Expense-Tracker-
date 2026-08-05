from expense import Expense
from storage import load_expenses, save_expenses
from datetime import datetime


def main():

    expenses = load_expenses()

    while True:

        print_menu()

        option = input("Opción: ")

        if option == "1":
            add_expense(expenses)

        elif option == "2":
            show_expenses(expenses)

        elif option == "3":
            delete_expense(expenses)

        elif option == "4":
            show_total(expenses)

        elif option == "5":
            search_category(expenses)

        elif option == "6":
            print("Saliendo...")
            break

        else:
            print("Opción inválida")


def print_menu():

    print("\nExpense Tracker")
    print("1. Añadir gasto")
    print("2. Ver gastos")
    print("3. Eliminar gasto")
    print("4. Ver total gastado")
    print("5. Buscar categoría")
    print("6. Salir")


def add_expense(expenses):

    categoria = input("Categoría: ")
    cantidad = input("Cantidad: ")
    fecha = input("Fecha (YYYY-MM-DD): ")
    descripcion = input("Descripción: ")

    try:

        datetime.strptime(fecha, "%Y-%m-%d")

    except ValueError:

        print("Fecha inválida.")
        return

    try:

        expense = Expense(
            categoria,
            cantidad,
            fecha,
            descripcion
        )

        expenses.append(expense)

        save_expenses(expenses)

        print("\nGasto añadido:")
        print(expense)

    except ValueError as e:

        print(e)


def show_expenses(expenses):

    if not expenses:

        print("\nNo hay gastos registrados.")
        return

    print("\nLista de gastos:")

    for i, expense in enumerate(expenses, start=1):

        print(f"{i}. {expense}")


def delete_expense(expenses):

    if not expenses:

        print("\nNo hay gastos para eliminar.")
        return

    print("\nLista de gastos:")

    for i, expense in enumerate(expenses, start=1):

        print(f"{i}. {expense}")

    try:

        choice = int(
            input("\nSeleccione el número del gasto a eliminar: ")
        )

        if 1 <= choice <= len(expenses):

            removed = expenses.pop(choice - 1)

            save_expenses(expenses)

            print("\nGasto eliminado:")
            print(removed)

        else:

            print("Número inválido.")

    except ValueError:

        print("Debe introducir un número.")


def show_total(expenses):

    total = 0

    for expense in expenses:

        total += expense.cantidad

    print(f"\nTotal gastado: ${total:.2f}")


def search_category(expenses):

    categoria = input("Categoría: ")

    found = False

    for expense in expenses:

        if expense.categoria.lower() == categoria.lower():

            print(expense)

            found = True

    if not found:

        print("No se encontraron gastos.")


if __name__ == "__main__":

    main()
