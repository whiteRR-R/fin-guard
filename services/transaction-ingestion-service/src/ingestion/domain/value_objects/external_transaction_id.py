from dataclasses import dataclass

from ingestion.domain.errors import InvalidIdentifierError


@dataclass(frozen=True, slots=True)
class ExternalTransactionId:
    value: str

    def __post_init__(self) -> None:
        if not self.value.strip():
            raise InvalidIdentifierError("External transaction id cannot be empty")
