
from decimal import Decimal, ROUND_HALF_UP


def calculate_fee(amount: Decimal) -> Decimal:
    """
    Calculate the transfer fee.

    Fee = maximum of 3% of the amount or $2.00.
    """
    amount = Decimal(str(amount))

    percentage_fee = amount * Decimal("0.03")
    minimum_fee = Decimal("2.00")

    fee = max(percentage_fee, minimum_fee)

    return fee.quantize(
        Decimal("0.01"),
        rounding=ROUND_HALF_UP
    )
