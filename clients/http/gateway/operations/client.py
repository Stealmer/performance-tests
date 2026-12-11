from clients.http.client import HTTPClient
from clients.http.gateway.client import build_gateway_http_client
from httpx import Response, QueryParams
from typing import TypedDict


class GetOperationsQueryDict(TypedDict):
    """
    Структура query-параметров для получения списка операций по счету.
    """
    accountId: str

class GetOperationsSummaryQueryDict(TypedDict):
    """
    Структура query-параметров для получения списка деталей операций по счету.
    """
    accountId: str

class MakeOperationRequestDict(TypedDict):
    """
    Базовая структура тела запроса для создания финансовой операции
    """
    status: str
    amount: float
    cardId: str
    accountId: str

class MakeFeeOperationRequestDict(MakeOperationRequestDict):
    """
    Структура запроса для создания операции комиссии.
    """
    pass

class MakeTopUpOperationRequestDict(MakeOperationRequestDict):
    """
    Структура запроса для создания операции пополнения.
    """
    pass

class MakeCashbackOperationRequestDict(MakeOperationRequestDict):
    """
    Структура запроса для создания операции кэшбэка.
    """
    pass

class MakeTransferOperationRequestDict(MakeOperationRequestDict):
    """
    Структура запроса для создания операции перевода.
    """
    pass

class MakePurchaseOperationRequestDict(MakeOperationRequestDict):
    """
    Структура запроса для создания операции покупки.
    """
    category: str

class MakeBillPaymentOperationRequestDict(MakeOperationRequestDict):
    """
    Структура запроса для создания операции оплаты по счету.
    """
    pass

class MakeCashWithdrawalOperationRequestDict(MakeOperationRequestDict):
    """
    Структура запроса для создания операции снятия наличных.
    """
    pass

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

    def get_operations_by_id_api(self, operation_id: str) -> Response:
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

def build_operations_gateway_http_client() -> OperationsGatewayHTTPClient:
    """
    Функция создает экземпляр OperationsGatewayHTTPClient с уже настроенным HTTP-клиентом.
    :return: Готовый к использованию экземпляр UsersGatewayHTTPClient.
    """
    return OperationsGatewayHTTPClient(client=build_gateway_http_client())