"""Integration tests: the real Inventory and the real pricing rules together. Nothing is mocked,
because both modules are fast, in memory and deterministic. Mocks are for slow or external parts."""
from datetime import date, timedelta
from decimal import Decimal

import pytest

from booking import Booking, book
from trailhead.inventory import Inventory, OutOfStock
from trailhead.pricing import PricingError, quote

START = date(2027, 3, 1)


@pytest.fixture
def inventory() -> Inventory:
    return Inventory({"tent": 2, "kayak": 1})


def free(inventory: Inventory, item: str, first: date, days: int) -> list[int]:
    return [inventory.available(item, first + timedelta(days=n)) for n in range(days)]


def test_booking_reserves_stock_and_prices_the_rental(inventory):
    booking = book(inventory, "tent", START, date(2027, 3, 8))

    assert isinstance(booking, Booking)
    assert booking.quote.total == Decimal("107.10")                  # 7 days, weekly discount
    assert booking.days[0] == START and booking.days[-1] == date(2027, 3, 7)
    assert free(inventory, "tent", START, 8) == [1, 1, 1, 1, 1, 1, 1, 2]


@pytest.mark.parametrize("days", [1, 6, 7, 30])
def test_both_modules_count_the_same_days(days):
    inventory = Inventory({"tent": 1})
    end = START + timedelta(days=days)

    reserved = inventory.reserve("tent", START, end)

    assert len(reserved) == quote("tent", START, end).days == days
    assert end not in reserved                                       # the return date: not reserved, not charged


def test_out_of_stock_stops_the_booking_and_reserves_nothing(inventory):
    book(inventory, "kayak", date(2027, 3, 3), date(2027, 3, 5))     # the only kayak: 3 and 4 March

    with pytest.raises(OutOfStock, match="kayak is not available on 2027-03-03"):
        book(inventory, "kayak", START, date(2027, 3, 6))            # 1 to 5 March overlaps

    assert free(inventory, "kayak", START, 5) == [1, 1, 0, 0, 1]     # 1 and 2 March were not kept


def test_a_rental_can_start_on_another_rentals_return_date(inventory):
    first = book(inventory, "kayak", START, date(2027, 3, 4))
    second = book(inventory, "kayak", date(2027, 3, 4), date(2027, 3, 6))

    assert set(first.days).isdisjoint(second.days)
    assert first.quote.total + second.quote.total == quote("kayak", START, date(2027, 3, 6)).total


def test_second_unit_can_be_booked_and_third_cannot(inventory):
    book(inventory, "tent", START, date(2027, 3, 3))
    book(inventory, "tent", START, date(2027, 3, 3))

    with pytest.raises(OutOfStock):
        book(inventory, "tent", date(2027, 3, 2), date(2027, 3, 4))
    assert free(inventory, "tent", START, 3) == [0, 0, 2]


def test_pricing_rejection_releases_the_reservation(inventory):
    """The inventory accepts 31 days; pricing does not. The booking must not keep the stock."""
    with pytest.raises(PricingError) as err:
        book(inventory, "tent", START, START + timedelta(days=31))

    assert err.value.code == "TOO_LONG"
    assert free(inventory, "tent", START, 31) == [2] * 31


def test_unknown_item_is_reported_by_the_inventory_first(inventory):
    """Seen only when the modules are joined: pricing alone answers UNKNOWN_ITEM, the booking answers OutOfStock."""
    with pytest.raises(PricingError):
        quote("canoe", START, date(2027, 3, 2))
    with pytest.raises(OutOfStock, match="canoe is not available"):
        book(inventory, "canoe", START, date(2027, 3, 2))


def test_item_priced_but_not_stocked_is_out_of_stock(inventory):
    with pytest.raises(OutOfStock):
        book(inventory, "stove", START, date(2027, 3, 2))            # stove has a price, this shop has none


def test_invalid_dates_are_rejected_before_anything_is_reserved(inventory):
    with pytest.raises(ValueError, match="end must be after start"):
        book(inventory, "tent", START, START)
    assert free(inventory, "tent", START, 2) == [2, 2]


def test_member_price_flows_through(inventory):
    assert book(inventory, "tent", START, date(2027, 3, 3), member=True).quote.total == Decimal("32.40")
