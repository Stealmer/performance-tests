from clients.http.client import HTTPClient
from clients.http.gateway.client import build_gateway_http_client
from httpx import Response, QueryParams
from typing import TypedDict

class OperationDict(TypedDict):
    """
    Описание структуры операции.
    """
    id: str
    type: str
    status: str
    amount: float
    cardId: str
    category: str
    createdAt: str
    accountId: str

class OperationSummaryDict(TypedDict):
    """
    Описание структуры подсчетов операций по счету.
    """
    spentAmount: float
    receivedAmount: float
    cashbackAmount: float

class OperationReceiptDict(TypedDict):
    """
    Описание структуры чека операции.
    """
    url: str
    document: str

class GetOperationsQueryDict(TypedDict):
    """
    Структура query-параметров для получения списка операций по счету.
    """
    accountId: str

class GetOperationsResponseDict(TypedDict):
    """
    Описание структуры ответа на получение операций по счету.
    """
    operations: list[OperationDict]

class GetOperationsSummaryQueryDict(TypedDict):
    """
    Структура query-параметров для получения подсчетов сумм операций по счету.
    """
    accountId: str

class GetOperationsSummaryResponseDict(TypedDict):
    """
    Описание структуры ответа на получение сумм операций по счету.
    """
    summary: OperationSummaryDict

class GetOperationReceiptResponseDict(TypedDict):
    """
    Описание структуры ответа на получение чека операции.
    """
    receipt: OperationReceiptDict

class GetOperationResponseDict(TypedDict):
    """
    Описание структуры ответа на получение операции.
    """
    operation: OperationDict

class MakeOperationRequestDict(TypedDict):
    """
    Базовая структура тела запроса для создания финансовой операции
    """
    status: str
    amount: float
    cardId: str
    accountId: str

class MakeOperationResponseDict(TypedDict):
    """
    Структура ответа создания операции
    """
    operation: OperationDict

class MakeFeeOperationRequestDict(MakeOperationRequestDict):
    """
    Структура запроса для создания операции комиссии.
    """
    pass

class MakeFeeOperationResponseDict(MakeOperationResponseDict):
    """
    Структура ответа создания операции комиссии.
    """
    pass

class MakeTopUpOperationRequestDict(MakeOperationRequestDict):
    """
    Структура запроса для создания операции пополнения.
    """
    pass

class MakeTopUpOperationResponseDict(MakeOperationResponseDict):
    """
    Структура ответа создания операции пополнения.
    """
    pass

class MakeCashbackOperationRequestDict(MakeOperationRequestDict):
    """
    Структура запроса для создания операции кэшбэка.
    """
    pass

class MakeCashbackOperationResponseDict(MakeOperationResponseDict):
    """
    Структура ответа создания операции кэшбэка.
    """
    pass

class MakeTransferOperationRequestDict(MakeOperationRequestDict):
    """
    Структура запроса для создания операции перевода.
    """
    pass

class MakeTransferOperationResponseDict(MakeOperationResponseDict):
    """
    Структура ответа создания операции перевода.
    """
    pass

class MakePurchaseOperationRequestDict(MakeOperationRequestDict):
    """
    Структура запроса для создания операции покупки.
    """
    category: str

class MakePurchaseOperationResponseDict(MakeOperationResponseDict):
    """
    Структура ответа создания операции покупки.
    """
    pass

class MakeBillPaymentOperationRequestDict(MakeOperationRequestDict):
    """
    Структура запроса для создания операции оплаты по счету.
    """
    pass

class MakeBillPaymentOperationResponseDict(MakeOperationResponseDict):
    """
    Структура ответа создания операции оплаты по счету.
    """
    pass

class MakeCashWithdrawalOperationRequestDict(MakeOperationRequestDict):
    """
    Структура запроса для создания операции снятия наличных.
    """
    pass

class MakeCashWithdrawalOperationResponseDict(MakeOperationResponseDict):
    """
    Структура ответа создания операции снятия наличных.
    """
    pass

def test_data(card_id, account_id):
    """
    Тестовые данные для запросов POST по операциям.
    :param card_id: Идентификатор карточки.
    :param account_id: Идентификатор счета.
    :return:
    """
    return MakeOperationRequestSchema(        status="COMPLETED",
        amount=55.77,
        cardId=card_id,
        accountId=account_id
    )

class OperationsGatewayHTTPClient(HTTPClient):
    """
    Клиент для взаимодействия с /api/v1/operations сервиса http-gateway
    """
    def get_operations_api(self, query: GetOperationsQueryDict) -> Response:
        """
        Выполняет GET-запрос на получение списка операций по Id счета.
        :param query: Словарь с параметрами запроса. {'accountId': '1234'}
        :return: Ответ сервера (объект httpx.Response)
        """
        return self.get('/api/v1/operations', params=QueryParams(**query))

    def get_operations_summary_api(self, query: GetOperationsSummaryQueryDict) -> Response:
        """
        Выполняет GET-запрос на получение списка деталей операций по Id счета.
        :param query: Словарь с параметрами запроса. {'accountId': '1234'}
        :return: Ответ сервера (объект httpx.Response)
        """
        return self.get('/api/v1/operations/operations-summary', params=QueryParams(**query))

    def get_operation_receipt_api(self, operation_id: str) -> Response:
        """
        Выполняет GET-запрос на получение чека операций.
        :param operation_id: Идентификатор операции.
        :return: Ответ сервера (объект httpx.Response)
        """
        return self.get(f'/api/v1/operations/operations-receipt/{operation_id}')

    def get_operation_api(self, operation_id: str) -> Response:
        """
        Выполняет GET-запрос на получение списка деталей операций по Id операции.
        :param operation_id: Идентификатор операции.
        :return: Ответ сервера (объект httpx.Response)
        """
        return self.get(f'/api/v1/operations/{operation_id}')

    def make_fee_operation_api(self, request: MakeFeeOperationRequestDict) -> Response:
        """
        Создает операцию комиссии.
        :param request: Тело запроса с параметрами операции.
        :return: Ответ сервера (объект httpx.Response)
        """
        return self.post('/api/v1/operations/make-fee-operation', json=request)

    def make_top_up_operation_api(self, request: MakeTopUpOperationRequestDict) -> Response:
        """
        Создает операцию пополнения счета.
        :param request: Тело запроса с параметрами операции.
        :return: Ответ сервера (объект httpx.Response)
        """
        return self.post('/api/v1/operations/make-top-up-operation', json=request)

    def make_cashback_operation_api(self, request: MakeCashbackOperationRequestDict) -> Response:
        """
        Создает операцию начисления кэшбэка.
        :param request: Тело запроса с параметрами операции.
        :return: Ответ сервера (объект httpx.Response)
        """
        return self.post('/api/v1/operations/make-cashback-operation', json=request)

    def make_transfer_operation_api(self, request: MakeTransferOperationRequestDict) -> Response:
        """
        Создает операцию перевода средств.
        :param request: Тело запроса с параметрами операции.
        :return: Ответ сервера (объект httpx.Response)
        """
        return self.post('/api/v1/operations/make-transfer-operation', json=request)

    def make_purchase_operation_api(self, request: MakePurchaseOperationRequestDict) -> Response:
        """
        Создает операцию покупки.
        :param request: Тело запроса с параметрами операции.
        :return: Ответ сервера (объект httpx.Response)
        """
        return self.post('/api/v1/operations/make-purchase-operation', json=request)

    def make_bill_payment_operation_api(self, request: MakeBillPaymentOperationRequestDict) -> Response:
        """
        Создает операцию оплаты счета.
        :param request: Тело запроса с параметрами операции.
        :return: Ответ сервера (объект httpx.Response)
        """
        return self.post('/api/v1/operations/make-bill-payment-operation', json=request)

    def make_cash_withdrawal_operation_api(self, request: MakeCashWithdrawalOperationRequestDict) -> Response:
        """
        Создает операцию снятия наличных средств.
        :param request: Тело запроса с параметрами операции.
        :return: Ответ сервера (объект httpx.Response)
        """
        return self.post('/api/v1/operations/make-cash-withdrawal-operation', json=request)

    def get_operations(self, account_id: str) -> GetOperationsResponseDict:
        """
        Инициализация GET-запроса, получение ответа и возврат JSON ответа.
        :param account_id: Идентификатор счета.
        :return: Ответ сервера (объект GetOperationsResponseDict).
        """
        query = GetOperationsQueryDict(accountId=account_id)
        response = self.get_operations_api(query)
        return response.json()

    def get_operations_summary(self, account_id: str) -> GetOperationsSummaryResponseDict:
        """
        Инициализация GET-запроса, получение ответа и возврат JSON ответа.
        :param account_id: Идентификатор счета.
        :return: Ответ сервера (объект GetOperationsSummaryResponseDict).
        """
        query = GetOperationsSummaryQueryDict(accountId=account_id)
        response = self.get_operations_summary_api(query)
        return response.json()

    def get_operation_receipt(self, operation_id: str) -> GetOperationReceiptResponseDict:
        """
        Инициализация GET-запроса, получение ответа и возврат JSON ответа.
        :param operation_id: Идентификатор операции.
        :return: Ответ сервера (объект GetOperationsSummaryResponseDict).
        """
        response = self.get_operation_receipt_api(operation_id=operation_id)
        return response.json()

    def get_operation(self, operation_id: str) -> GetOperationResponseDict:
        """
        Инициализация GET-запроса, получение ответа и возврат JSON ответа.
        :param operation_id: Идентификатор операции.
        :return: Ответ сервера (объект GetOperationResponseDict).
        """
        response = self.get_operation_api(operation_id=operation_id)
        return response.json()

    def make_fee_operation(self, card_id: str, account_id: str) -> MakeFeeOperationResponseDict:
        """
        Инициализация POST-запроса, подготовка тела запроса, получение ответа и возврат JSON ответа.
        :param card_id: Идентификатор карточки.
        :param account_id: Идентификатор счета.
        :return: Ответ сервера (объект MakeFeeOperationResponseDict)
        """
        request = test_data(card_id, account_id)
        response = self.make_fee_operation_api(request)
        return response.json()

    def make_top_up_operation(self, card_id: str, account_id: str) -> MakeTopUpOperationResponseDict:
        """
        Инициализация POST-запроса, подготовка тела запроса, получение ответа и возврат JSON ответа.
        :param card_id: Идентификатор карточки.
        :param account_id: Идентификатор счета.
        :return: Ответ сервера (объект MakeTopUpOperationResponseDict)
        """
        request = test_data(card_id, account_id)
        response = self.make_top_up_operation_api(request)
        return response.json()

    def make_cashback_operation(self, card_id: str, account_id: str) -> MakeCashbackOperationResponseDict:
        """
        Инициализация POST-запроса, подготовка тела запроса, получение ответа и возврат JSON ответа.
        :param card_id: Идентификатор карточки.
        :param account_id: Идентификатор счета.
        :return: Ответ сервера (объект MakeCashbackOperationResponseDict)
        """
        request = test_data(card_id, account_id)
        response = self.make_cashback_operation_api(request)
        return response.json()

    def make_transfer_operation(self, card_id: str, account_id: str) -> MakeTransferOperationResponseDict:
        """
        Инициализация POST-запроса, подготовка тела запроса, получение ответа и возврат JSON ответа.
        :param card_id: Идентификатор карточки.
        :param account_id: Идентификатор счета.
        :return: Ответ сервера (объект MakeTransferOperationResponseDict)
        """
        request = test_data(card_id, account_id)
        response = self.make_transfer_operation_api(request)
        return response.json()

    def make_purchase_operation(self, card_id: str, account_id: str) -> MakePurchaseOperationResponseDict:
        """
        Инициализация POST-запроса, подготовка тела запроса, получение ответа и возврат JSON ответа.
        :param card_id: Идентификатор карточки.
        :param account_id: Идентификатор счета.
        :return: Ответ сервера (объект MakePurchaseOperationResponseDict)
        """
        request = MakePurchaseOperationRequestDict(
            status="COMPLETED",
            amount=55.77,
            cardId=card_id,
            accountId=account_id,
            category="FINANCE"
        )
        response = self.make_purchase_operation_api(request)
        return response.json()

    def make_bill_payment_operation(self, card_id: str, account_id: str) -> MakeBillPaymentOperationResponseDict:
        """
        Инициализация POST-запроса, подготовка тела запроса, получение ответа и возврат JSON ответа.
        :param card_id: Идентификатор карточки.
        :param account_id: Идентификатор счета.
        :return: Ответ сервера (объект MakeBillPaymentOperationResponseDict)
        """
        request = test_data(card_id, account_id)
        response = self.make_bill_payment_operation_api(request)
        return response.json()

    def make_cash_withdrawal_operation(self, card_id: str, account_id: str) -> MakeCashWithdrawalOperationResponseDict:
        """
        Инициализация POST-запроса, подготовка тела запроса, получение ответа и возврат JSON ответа.
        :param card_id: Идентификатор карточки.
        :param account_id: Идентификатор счета.
        :return: Ответ сервера (объект MakeCashWithdrawalOperationResponseDict)
        """
        request = test_data(card_id, account_id)
        response = self.make_cash_withdrawal_operation_api(request)
        return response.json()

def build_operations_gateway_http_client() -> OperationsGatewayHTTPClient:
    """
    Функция создает экземпляр OperationsGatewayHTTPClient с уже настроенным HTTP-клиентом.
    :return: Готовый к использованию экземпляр UsersGatewayHTTPClient.
    """
    return OperationsGatewayHTTPClient(client=build_gateway_http_client())