import pytest

from expense import Expense
from project import (
    show_total,
    search_category,
    delete_expense
)


def test_show_total(capsys):

    expenses = [

        Expense(
            "Food",
            10,
            "2026-07-14",
            "Pizza"
        ),

        Expense(
            "Transport",
            5,
            "2026-07-14",
            "Bus"
        )

    ]

    show_total(expenses)

    captured = capsys.readouterr()

    assert "Total gastado: $15.00" in captured.out


def test_search_category(capsys, monkeypatch):

    expenses = [

        Expense(
            "Food",
            10,
            "2026-07-14",
            "Pizza"
        ),

        Expense(
            "Transport",
            5,
            "2026-07-14",
            "Bus"
        )

    ]

    monkeypatch.setattr(
        "builtins.input",
        lambda _: "Food"
    )

    search_category(expenses)

    captured = capsys.readouterr()

    assert "Categoria: Food" in captured.out


def test_delete_expense(monkeypatch):

    expenses = [

        Expense(
            "Food",
            10,
            "2026-07-14",
            "Pizza"
        ),

        Expense(
            "Transport",
            5,
            "2026-07-14",
            "Bus"
        )

    ]

    monkeypatch.setattr(
        "builtins.input",
        lambda _: "1"
    )

    monkeypatch.setattr(
        "project.save_expenses",
        lambda expenses: None
    )

    delete_expense(expenses)

    assert len(expenses) == 1
    assert expenses[0].categoria == "Transport"
