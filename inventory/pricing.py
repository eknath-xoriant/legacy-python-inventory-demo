"""Price calculation with tiers, tax and rounding."""
from decimal import ROUND_HALF_UP, Decimal

TAX_RATES = {"standard": Decimal("0.20"), "reduced": Decimal("0.05"), "zero": Decimal("0")}
TIERS = [(100, Decimal("0.10")), (50, Decimal("0.05")), (10, Decimal("0.02"))]


def quantize(value):
    return Decimal(value).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)


def tier_discount(quantity):
    for threshold, rate in TIERS:
        if quantity >= threshold:
            return rate
    return Decimal("0")


def line_price(unit_price, quantity, tax_band="standard"):
    if tax_band not in TAX_RATES:
        raise KeyError(tax_band)
    gross = Decimal(str(unit_price)) * quantity
    discounted = gross * (1 - tier_discount(quantity))
    return quantize(discounted * (1 + TAX_RATES[tax_band]))


def order_total(order, tax_band="standard"):
    return quantize(
        sum((line_price(l.product.price, l.quantity, tax_band) for l in order.lines), Decimal("0"))
    )
