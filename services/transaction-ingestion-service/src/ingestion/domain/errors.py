class DomainError(Exception):
    pass


class InvalidIdentifierError(DomainError):
    pass


class InvalidMoneyError(DomainError):
    pass


class InvalidCounterpartyError(DomainError):
    pass
