import pytest
from btth01 import deposit, transfer

def test_deposit_success():
    initial_balance = 0
    updated_balance = deposit(initial_balance, 500000)
    assert updated_balance == 500000


def test_transfer_insufficient_balance():
    initial_balance = 300000
    with pytest.raises(IndexError):
        transfer(initial_balance, 500000)


def test_invalid_amount():
    initial_balance = 50000
    with pytest.raises(ValueError):
        deposit(initial_balance, -100000)