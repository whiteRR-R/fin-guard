from dataclasses import dataclass
from decimal import Decimal

from ingestion.domain.enum.currency import CurrencyType
from ingestion.domain.errors import InvalidMoneyError


@dataclass(frozen=True, slots=True, kw_only=True)
class Money:
    amount: Decimal
    currency: CurrencyType

    def __post_init__(self) -> None:
        if not isinstance(self.amount, Decimal):
            raise InvalidMoneyError("Amount must be Decimal")

        if not self.amount.is_finite():
            raise InvalidMoneyError("Amount must be a finite number")

        if self.amount <= 0:
            raise InvalidMoneyError("Amount must be greater than zero")
