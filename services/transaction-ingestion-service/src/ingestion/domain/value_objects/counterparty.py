from dataclasses import dataclass

from ingestion.domain.enum.operation import OperationType
from ingestion.domain.errors import InvalidCounterpartyError
from ingestion.domain.value_objects.customer_id import CustomerId


@dataclass(frozen=True, slots=True)
class P2PTransferDetails:
    card_mask: str | None = None
    phone_number: str | None = None
    bank_name: str | None = None
    internal_customer_id: CustomerId | None = None

    def __post_init__(self) -> None:
        if self.card_mask is None and self.phone_number is None:
            raise InvalidCounterpartyError("Card mask or phone number is required")

        if self.card_mask is not None:
            self._validate_card_mask(self.card_mask)

    @staticmethod
    def _validate_card_mask(card_mask: str) -> None:
        if not 12 <= len(card_mask) <= 19:
            raise InvalidCounterpartyError("Card mask must be 12-19 characters long")

        if not all(char.isdigit() or char == "*" for char in card_mask):
            raise InvalidCounterpartyError("Card mask can contain only digits and *")

        if "*" not in card_mask:
            raise InvalidCounterpartyError("Full card number is not allowed")

        if not card_mask[-4:].isdigit():
            raise InvalidCounterpartyError("Card mask must end with 4 digits")


@dataclass(frozen=True, slots=True)
class BankWithdrawalDetails:
    terminal_id: str
    bank_name: str | None = None
    location: str | None = None

    def __post_init__(self) -> None:
        if not self.terminal_id.strip():
            raise InvalidCounterpartyError("Terminal id cannot be empty")


@dataclass(frozen=True, slots=True)
class CryptoTransferDetails:
    wallet_address: str
    provider_name: str | None = None

    def __post_init__(self) -> None:
        if not self.wallet_address.strip():
            raise InvalidCounterpartyError("Wallet address cannot be empty")

        if " " in self.wallet_address:
            raise InvalidCounterpartyError("Wallet address cannot contain spaces")


CounterpartyDetails = P2PTransferDetails | BankWithdrawalDetails | CryptoTransferDetails


@dataclass(frozen=True, slots=True)
class Counterparty:
    type: OperationType
    details: CounterpartyDetails

    @classmethod
    def create_p2p(
        cls,
        card_mask: str | None = None,
        phone_number: str | None = None,
        bank_name: str | None = None,
        internal_customer_id: CustomerId | None = None,
    ) -> "Counterparty":
        details = P2PTransferDetails(
            card_mask=card_mask,
            phone_number=phone_number,
            bank_name=bank_name,
            internal_customer_id=internal_customer_id,
        )
        return cls(type=OperationType.TRANSFER, details=details)

    @classmethod
    def create_withdrawal(
        cls,
        terminal_id: str,
        bank_name: str | None = None,
        location: str | None = None,
    ) -> "Counterparty":
        details = BankWithdrawalDetails(
            terminal_id=terminal_id,
            bank_name=bank_name,
            location=location,
        )
        return cls(type=OperationType.CASH_WITHDRAWAL, details=details)

    @classmethod
    def create_crypto_transfer(
        cls,
        wallet_address: str,
        provider_name: str | None = None,
    ) -> "Counterparty":
        details = CryptoTransferDetails(
            wallet_address=wallet_address,
            provider_name=provider_name,
        )
        return cls(type=OperationType.CRYPTO_TRANSFER, details=details)
