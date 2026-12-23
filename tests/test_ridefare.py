import pytest

from ridefare_eewzp_v9 import RideFare


def test_change_passengers():
    fare = RideFare(4505)
    assert fare.passengers == 1
    assert fare.receipt == "45,05 ₽"
    fare.passengers = 3
    assert fare.total_kopecks == 13515
    assert fare.receipt == "135,15 ₽"


@pytest.mark.parametrize("price, count, text", [
    (1, 1, "0,01 ₽"),
    (99, 2, "1,98 ₽"),
    (4500, 4, "180,00 ₽"),
])
def test_receipt(price, count, text):
    assert RideFare(price, count).receipt == text


@pytest.mark.parametrize("value, error", [
    (0, ValueError), (-1, ValueError), (True, TypeError),
    (1.5, TypeError), ("2", TypeError), (None, TypeError),
])
def test_invalid_input(value, error):
    with pytest.raises(error):
        RideFare(value)
    with pytest.raises(error):
        RideFare(4500, value)
    fare = RideFare(4500, 2)
    with pytest.raises(error):
        fare.passengers = value
    assert fare.passengers == 2
    assert fare.total_kopecks == 9000


def test_total_is_read_only():
    fare = RideFare(3500)
    with pytest.raises(AttributeError):
        fare.total_kopecks = 0
