from decimal import Decimal

import pytest

from ingestion.domain.enum.currency import CurrencyType
from ingestion.domain.enum.operation import OperationType
from ingestion.domain.errors import (
    InvalidCounterpartyError,
    InvalidIdentifierError,
    InvalidMoneyError,
)
from ingestion.domain.value_objects.counterparty import Counterparty
from ingestion.domain.value_objects.customer_id import CustomerId
from ingestion.domain.value_objects.external_transaction_id import (
    ExternalTransactionId,
)
from ingestion.domain.value_objects.money import Money


def test_money_is_created_with_positive_decimal() -> None:
    money = Money(amount=Decimal("100.50"), currency=CurrencyType.KZT)

    assert money.amount == Decimal("100.50")
    assert money.currency == CurrencyType.KZT


@pytest.mark.parametrize("amount", [Decimal("0"), Decimal("-1"), Decimal("Infinity")])
def test_money_rejects_invalid_amount(amount: Decimal) -> None:
    with pytest.raises(InvalidMoneyError):
        Money(amount=amount, currency=CurrencyType.USD)


def test_money_rejects_float() -> None:
    with pytest.raises(InvalidMoneyError):
        Money(amount=0.1, currency=CurrencyType.USD)  # type: ignore[arg-type]


def test_money_is_compared_by_value() -> None:
    assert Money(amount=Decimal("1"), currency=CurrencyType.USD) == Money(
        amount=Decimal("1"), currency=CurrencyType.USD
    )
    assert Money(amount=Decimal("1"), currency=CurrencyType.USD) != Money(
        amount=Decimal("1"), currency=CurrencyType.EUR
    )


def test_currency_knows_if_it_is_crypto() -> None:
    assert CurrencyType.BTC.is_crypto
    assert not CurrencyType.KZT.is_crypto


@pytest.mark.parametrize("identifier", [CustomerId, ExternalTransactionId])
def test_string_identifiers_reject_empty_value(identifier: type) -> None:
    with pytest.raises(InvalidIdentifierError):
        identifier("   ")


def test_p2p_counterparty_accepts_card_mask() -> None:
    counterparty = Counterparty.create_p2p(card_mask="440043******1234")

    assert counterparty.type == OperationType.TRANSFER
    assert counterparty.details.card_mask == "440043******1234"


def test_p2p_counterparty_accepts_phone_without_card() -> None:
    counterparty = Counterparty.create_p2p(phone_number="+77001234567")

    assert counterparty.details.phone_number == "+77001234567"


def test_p2p_counterparty_requires_card_or_phone() -> None:
    with pytest.raises(InvalidCounterpartyError):
        Counterparty.create_p2p(bank_name="Kaspi")


@pytest.mark.parametrize(
    "card_mask",
    ["4400430012341234", "4400 43** **** 1234", "440043******12**", "1234**"],
)
def test_p2p_counterparty_rejects_invalid_card_mask(card_mask: str) -> None:
    with pytest.raises(InvalidCounterpartyError):
        Counterparty.create_p2p(card_mask=card_mask)


def test_counterparties_with_different_cards_are_not_equal() -> None:
    first = Counterparty.create_p2p(card_mask="440043******1234")
    second = Counterparty.create_p2p(card_mask="440043******9999")

    assert first != second


def test_withdrawal_requires_terminal_id() -> None:
    with pytest.raises(InvalidCounterpartyError):
        Counterparty.create_withdrawal(terminal_id="  ")


def test_crypto_transfer_has_crypto_operation_type() -> None:
    counterparty = Counterparty.create_crypto_transfer(wallet_address="0xABC123")

    assert counterparty.type == OperationType.CRYPTO_TRANSFER


@pytest.mark.parametrize("wallet_address", ["", "0xABC 123"])
def test_crypto_transfer_rejects_invalid_wallet(wallet_address: str) -> None:
    with pytest.raises(InvalidCounterpartyError):
        Counterparty.create_crypto_transfer(wallet_address=wallet_address)
