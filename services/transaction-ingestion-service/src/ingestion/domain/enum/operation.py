from enum import Enum


class OperationType(Enum):
    TRANSFER = "TRANSFER"
    CASH_WITHDRAWAL = "CASH_WITHDRAWAL"
    CRYPTO_TRANSFER = "CRYPTO_TRANSFER"
