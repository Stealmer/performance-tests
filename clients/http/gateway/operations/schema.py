from pydantic import BaseModel, Field, ConfigDict, HttpUrl
from enum import StrEnum
from datetime import datetime
from tools.fakers import fake

class OperationType(StrEnum):
    FEE = 'FEE'
    TOP_UP = 'TOP_UP'
    PURCHASE = 'PURCHASE'
    CASHBACK = 'CASHBACK'
    TRANSFER = 'TRANSFER'
    BILL_PAYMENT = 'BILL_PAYMENT'
    CASH_WITHDRAWAL = 'CASH_WITHDRAWAL'

class OperationStatus(StrEnum):
    FAILED = 'FAILED'
    COMPLETED = 'COMPLETED'
    IN_PROGRESS = 'IN_PROGRESS'
    UNSPECIFIED = 'UNSPECIFIED'
    
class OperationSchema(BaseModel):
    """
    Описание структуры операции.
    """
    id: str
    type: OperationType
    status: OperationStatus
    amount: float
    card_id: str = Field(alias='cardId')
    category: str
    created_at: datetime = Field(alias='createdAt')
    account_id: str = Field(alias='accountId')

class OperationSummarySchema(BaseModel):
    """
    Описание структуры подсчетов операций по счету.
    """
    spent_amount: float = Field(alias='spentAmount')
    received_amount: float = Field(alias='receivedAmount')
    cashback_amount: float = Field(alias='cashbackAmount')

class OperationReceiptSchema(BaseModel):
    """
    Описание структуры чека операции.
    """
    url: HttpUrl
    document: str

class GetOperationsQuerySchema(BaseModel):
    """
    Структура query-параметров для получения списка операций по счету.
    """
    model_config = ConfigDict(populate_by_name=True)

    account_id: str = Field(alias='accountId')

class GetOperationsResponseSchema(BaseModel):
    """
    Описание структуры ответа на получение операций по счету.
    """
    operations: list[OperationSchema]

class GetOperationsSummaryQuerySchema(BaseModel):
    """
    Структура query-параметров для получения подсчетов сумм операций по счету.
    """
    model_config = ConfigDict(populate_by_name=True)

    account_id: str = Field(alias='accountId')

class GetOperationsSummaryResponseSchema(BaseModel):
    """
    Описание структуры ответа на получение сумм операций по счету.
    """
    summary: OperationSummarySchema

class GetOperationReceiptResponseSchema(BaseModel):
    """
    Описание структуры ответа на получение чека операции.
    """
    receipt: OperationReceiptSchema

class GetOperationResponseSchema(BaseModel):
    """
    Описание структуры ответа на получение операции.
    """
    operation: OperationSchema

class MakeOperationRequestSchema(BaseModel):
    """
    Базовая структура тела запроса для создания финансовой операции c генерацией faker.
    """
    model_config = ConfigDict(populate_by_name=True)

    status: OperationStatus = Field(default_factory=lambda: fake.enum(OperationStatus))
    amount: float = Field(default_factory=fake.amount)
    card_id: str = Field(alias='cardId')
    account_id: str = Field(alias='accountId')

class MakeOperationResponseSchema(BaseModel):
    """
    Структура ответа создания операции
    """
    operation: OperationSchema

class MakeFeeOperationRequestSchema(MakeOperationRequestSchema):
    """
    Структура запроса для создания операции комиссии.
    """
    pass

class MakeFeeOperationResponseSchema(MakeOperationResponseSchema):
    """
    Структура ответа создания операции комиссии.
    """
    pass

class MakeTopUpOperationRequestSchema(MakeOperationRequestSchema):
    """
    Структура запроса для создания операции пополнения.
    """
    pass

class MakeTopUpOperationResponseSchema(MakeOperationResponseSchema):
    """
    Структура ответа создания операции пополнения.
    """
    pass

class MakeCashbackOperationRequestSchema(MakeOperationRequestSchema):
    """
    Структура запроса для создания операции кэшбэка.
    """
    pass

class MakeCashbackOperationResponseSchema(MakeOperationResponseSchema):
    """
    Структура ответа создания операции кэшбэка.
    """
    pass

class MakeTransferOperationRequestSchema(MakeOperationRequestSchema):
    """
    Структура запроса для создания операции перевода.
    """
    pass

class MakeTransferOperationResponseSchema(MakeOperationResponseSchema):
    """
    Структура ответа создания операции перевода.
    """
    pass

class MakePurchaseOperationRequestSchema(MakeOperationRequestSchema):
    """
    Структура запроса для создания операции покупки с генерацией faker.
    """
    category: str = Field(default_factory=fake.category)

class MakePurchaseOperationResponseSchema(MakeOperationResponseSchema):
    """
    Структура ответа создания операции покупки.
    """
    pass

class MakeBillPaymentOperationRequestSchema(MakeOperationRequestSchema):
    """
    Структура запроса для создания операции оплаты по счету.
    """
    pass

class MakeBillPaymentOperationResponseSchema(MakeOperationResponseSchema):
    """
    Структура ответа создания операции оплаты по счету.
    """
    pass

class MakeCashWithdrawalOperationRequestSchema(MakeOperationRequestSchema):
    """
    Структура запроса для создания операции снятия наличных.
    """
    pass

class MakeCashWithdrawalOperationResponseSchema(MakeOperationResponseSchema):
    """
    Структура ответа создания операции снятия наличных.
    """
    pass