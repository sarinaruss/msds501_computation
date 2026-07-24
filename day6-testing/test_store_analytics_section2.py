"""
test_store_analytics.py

Starter file for the "write your own tests" exercise.

pytest and the module under test are already imported below, and there's
one fully-worked example test to show you the pattern. Everything after
that is up to you: add your own test functions (name them test_something)
that check store_analytics.py against its docstrings.

Run your tests from this folder with:
    pytest -v
"""

import pytest
from store_analytics import (
    parse_order_row,
    compute_line_total,
    summarize_by_product,
    top_n_products,
    apply_bulk_discount,
    loyalty_tier,
    load_orders_from_csv,
    write_top_products_report,
)


# --- Example test (already written for you) -------------------------------

def test_parse_order_row_valid_row():
    row = ["1001", "Widget", "4", "9.99", "alice@example.com"]
    order = parse_order_row(row)
    assert order == {
        "order_id": "1001",
        "product": "widget",
        "quantity": 4,
        "unit_price": 9.99,
        "customer_email": "alice@example.com",
    }


# --- Your tests go below here ----------------------------------------------

# test if "abc" raises a ValueError
def test_parse_order_ValueError1():
    row = ["1004", "Gizmo", "abc", "3.50", "dave@example.com"]
    with pytest.raises(ValueError):
        parse_order_row(row)


# test if "-1" raises ValueError
def test_parse_order_ValueError2():
    row = ["1003", "Widget", "-1", "5.00", "carol@example.com"]
    with pytest.raises(ValueError):
        parse_order_row(row)


# test if total is equal to quantity*unit_price rounded to 2 digits
def test_compute_line_total():
    order = {
        "order_id": "1002",
        "product": "gadget",
        "quantity": 2,
        "unit_price": 19.99,
        "customer_email": "bob@example.com",
    }
    assert compute_line_total(order) == 39.98


# test if empty input list returns empty dictionary
def test_summarize_by_product_empty():
    assert summarize_by_product([]) == {}


# testing a single order (gadget)
def test_summarize_by_product():
    orders = [{
        "order_id": "1002",
        "product": "gadget",
        "quantity": 2,
        "unit_price": 19.99,
        "customer_email": "bob@example.com",
    }]
    assert summarize_by_product(orders) == {"gadget": {"total_quantity": 2, "total_revenue": 39.98, "order_count": 1}}


def test_loyalty_tier_error():
    total_spent = -5
    with pytest.raises(ValueError):
        loyalty_tier(total_spent)


def test_loyalty_tier_zero():
    total_spent = 0
    assert loyalty_tier(total_spent) == "none"


def test_loyalty_tier_silver():
    total_spent = 100
    assert loyalty_tier(total_spent) == "silver"


def test_loyalty_tier_gold():
    total_spent = 500
    assert loyalty_tier(total_spent) == "gold"


def test_loyalty_tier_platinum():
    total_spent = 1000
    assert loyalty_tier(total_spent) == "platinum"