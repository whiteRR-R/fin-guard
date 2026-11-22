from enum import Enum


class CurrencyType(Enum):
    USD = "USD"
    EUR = "EUR"
    KZT = "KZT"
    RUB = "RUB"

    USDT = "USDT"
    BTC = "BTC"
    ETH = "ETH"
    SOL = "SOL"

    @property
    def is_crypto(self) -> bool:
        return self in {
            CurrencyType.USDT,
            CurrencyType.BTC,
            CurrencyType.ETH,
            CurrencyType.SOL,
        }
