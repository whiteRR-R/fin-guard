from datetime import datetime

from ingestion.domain.enum.transaction_status import TransactionStatusType
from ingestion.domain.enum.transfer_direction import TransferDirectionType
from ingestion.domain.value_objects.company_id import CompanyId
from ingestion.domain.value_objects.counterparty import Counterparty
from ingestion.domain.value_objects.customer_id import CustomerId
from ingestion.domain.value_objects.money import Money
from ingestion.domain.value_objects.transaction_id import TransactionId


class Transaction:
    def __init__(
        self,
        transaction_id: TransactionId,
        company_id: CompanyId,
        consumer_id: CustomerId,
        transfer_direction: TransferDirectionType,
        created_at: datetime,
        status: TransactionStatusType,
        money: Money,
        counterparty: Counterparty,
    ) -> None:
        self._transaction_id=transaction_id
        self._company_id=company_id
        self._consumer_id=consumer_id
        self._transfer_direction=transfer_direction
        self._status = status
        self._money=money
        self._counterparty=counterparty
        self._created_at=created_at

    
    @classmethod
    def restore(
        cls,
        transaction_id: TransactionId,
        company_id: CompanyId,
        consumer_id: CustomerId,
        transfer_direction: TransferDirectionType,
        created_at: datetime,
        status: TransactionStatusType,
        money: Money,
        counterparty: Counterparty,
    ):
        return cls(
        transaction_id=transaction_id,
        company_id=company_id,
        consumer_id=consumer_id,
        transfer_direction=transfer_direction,
        created_at=created_at,
        status=status,
        money=money,
        counterparty =counterparty,
        )
