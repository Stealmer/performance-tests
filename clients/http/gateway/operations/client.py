from clients.http.client import HTTPClient, HTTPClientExtensions # Импортируем тип extensions
from clients.http.gateway.client import build_gateway_http_client, build_gateway_locust_http_client
from httpx import Response, QueryParams
from clients.http.gateway.operations.schema import *
from locust.env import Environment

from httpx_client import client


class OperationsGatewayHTTPClient(HTTPClient):
    """
    Клиент для взаимодействия с /api/v1/operations сервиса http-gateway
    """
    def get_operations_api(self, query: GetOperationsQuerySchema) -> Response:
        """
        Выполняет GET-запрос на получение списка операций по Id счета.
        :param query: Объект с параметрами запроса. {'account_id': '1234'}
        :return: Ответ сервера (объект httpx.Response)
        """
        return self.get(
            '/api/v1/operations',
            params=QueryParams(**query.model_dump(by_alias=True)),
            extensions=HTTPClientExtensions(route='/api/v1/operations')
            # Явно передаём логическое имя маршрута

        )

    def get_operations_summary_api(self, query: GetOperationsSummaryQuerySchema) -> Response:
        """
        Выполняет GET-запрос на получение списка деталей операций по Id счета.
        :param query: Объект с параметрами запроса. {'accountId': '1234'}
        :return: Ответ сервера (объект httpx.Response)
        """
        return self.get('/api/v1/operations/operations-summary',
                        params=QueryParams(**query.model_dump(by_alias=True)))

    def get_operation_receipt_api(self, operation_id: str) -> Response:
        """
        Выполняет GET-запрос на получение чека операций.
        :param operation_id: Идентификатор операции.
        :return: Ответ сервера (объект httpx.Response)
        """
        return self.get(
            f'/api/v1/operations/operations-receipt/{operation_id}',
            extensions=HTTPClientExtensions(route='/api/v1/operations/operations-receipt/{operation_id}')
            # Явно передаём логическое имя маршрута
        )

    def get_operation_api(self, operation_id: str) -> Response:
        """
        Выполняет GET-запрос на получение списка деталей операций по Id операции.
        :param operation_id: Идентификатор операции.
        :return: Ответ сервера (объект httpx.Response)
        """
        return self.get(
            f'/api/v1/operations/{operation_id}',
            extensions=HTTPClientExtensions(route='/api/v1/operations/{operation_id}')
            # Явно передаём логическое имя маршрута
        )

    def make_fee_operation_api(self, request: MakeFeeOperationRequestSchema) -> Response:
        """
        Создает операцию комиссии.
        :param request: Тело запроса с параметрами операции.
        :return: Ответ сервера (объект httpx.Response)
        """
        return self.post('/api/v1/operations/make-fee-operation', json=request.model_dump(by_alias=True))

    def make_top_up_operation_api(self, request: MakeTopUpOperationRequestSchema) -> Response:
        """
        Создает операцию пополнения счета.
        :param request: Тело запроса с параметрами операции.
        :return: Ответ сервера (объект httpx.Response)
        """
        return self.post('/api/v1/operations/make-top-up-operation', json=request.model_dump(by_alias=True))

    def make_cashback_operation_api(self, request: MakeCashbackOperationRequestSchema) -> Response:
        """
        Создает операцию начисления кэшбэка.
        :param request: Тело запроса с параметрами операции.
        :return: Ответ сервера (объект httpx.Response)
        """
        return self.post('/api/v1/operations/make-cashback-operation', json=request.model_dump(by_alias=True))

    def make_transfer_operation_api(self, request: MakeTransferOperationRequestSchema) -> Response:
        """
        Создает операцию перевода средств.
        :param request: Тело запроса с параметрами операции.
        :return: Ответ сервера (объект httpx.Response)
        """
        return self.post('/api/v1/operations/make-transfer-operation', json=request.model_dump(by_alias=True))

    def make_purchase_operation_api(self, request: MakePurchaseOperationRequestSchema) -> Response:
        """
        Создает операцию покупки.
        :param request: Тело запроса с параметрами операции.
        :return: Ответ сервера (объект httpx.Response)
        """
        return self.post('/api/v1/operations/make-purchase-operation', json=request.model_dump(by_alias=True))

    def make_bill_payment_operation_api(self, request: MakeBillPaymentOperationRequestSchema) -> Response:
        """
        Создает операцию оплаты счета.
        :param request: Тело запроса с параметрами операции.
        :return: Ответ сервера (объект httpx.Response)
        """
        return self.post('/api/v1/operations/make-bill-payment-operation', json=request.model_dump(by_alias=True))

    def make_cash_withdrawal_operation_api(self, request: MakeCashWithdrawalOperationRequestSchema) -> Response:
        """
        Создает операцию снятия наличных средств.
        :param request: Тело запроса с параметрами операции.
        :return: Ответ сервера (объект httpx.Response)
        """
        return self.post('/api/v1/operations/make-cash-withdrawal-operation', json=request.model_dump(by_alias=True))

    def get_operations(self, account_id: str) -> GetOperationsResponseSchema:
        """
        Инициализация GET-запроса, получение ответа и возврат JSON ответа.
        :param account_id: Идентификатор счета.
        :return: Ответ сервера (объект GetOperationsResponseSchema).
        """
        query = GetOperationsQuerySchema(account_id=account_id)
        response = self.get_operations_api(query)
        return GetOperationsResponseSchema.model_validate_json(response.text)

    def get_operations_summary(self, account_id: str) -> GetOperationsSummaryResponseSchema:
        """
        Инициализация GET-запроса, получение ответа и возврат JSON ответа.
        :param account_id: Идентификатор счета.
        :return: Ответ сервера (объект GetOperationsSummaryResponseSchema).
        """
        query = GetOperationsSummaryQuerySchema(account_id=account_id)
        response = self.get_operations_summary_api(query)
        return GetOperationsSummaryResponseSchema.model_validate_json(response.text)

    def get_operation_receipt(self, operation_id: str) -> GetOperationReceiptResponseSchema:
        """
        Инициализация GET-запроса, получение ответа и возврат JSON ответа.
        :param operation_id: Идентификатор операции.
        :return: Ответ сервера (объект GetOperationsSummaryResponseSchema).
        """
        response = self.get_operation_receipt_api(operation_id=operation_id)
        return GetOperationReceiptResponseSchema.model_validate_json(response.text)

    def get_operation(self, operation_id: str) -> GetOperationResponseSchema:
        """
        Инициализация GET-запроса, получение ответа и возврат JSON ответа.
        :param operation_id: Идентификатор операции.
        :return: Ответ сервера (объект GetOperationResponseSchema).
        """
        response = self.get_operation_api(operation_id=operation_id)
        return GetOperationResponseSchema.model_validate_json(response.text)

    def make_fee_operation(self, card_id: str, account_id: str) -> MakeFeeOperationResponseSchema:
        """
        Инициализация POST-запроса, подготовка тела запроса, получение ответа и возврат JSON ответа.
        :param card_id: Идентификатор карточки.
        :param account_id: Идентификатор счета.
        :return: Ответ сервера (объект MakeFeeOperationResponseSchema)
        """
        request = MakeFeeOperationRequestSchema(card_id=card_id, account_id=account_id)
        response = self.make_fee_operation_api(request)
        return MakeFeeOperationResponseSchema.model_validate_json(response.text)

    def make_top_up_operation(self, card_id: str, account_id: str) -> MakeTopUpOperationResponseSchema:
        """
        Инициализация POST-запроса, подготовка тела запроса, получение ответа и возврат JSON ответа.
        :param card_id: Идентификатор карточки.
        :param account_id: Идентификатор счета.
        :return: Ответ сервера (объект MakeTopUpOperationResponseSchema)
        """
        request = MakeTopUpOperationRequestSchema(card_id=card_id, account_id=account_id)
        response = self.make_top_up_operation_api(request)
        return MakeTopUpOperationResponseSchema.model_validate_json(response.text)

    def make_cashback_operation(self, card_id: str, account_id: str) -> MakeCashbackOperationResponseSchema:
        """
        Инициализация POST-запроса, подготовка тела запроса, получение ответа и возврат JSON ответа.
        :param card_id: Идентификатор карточки.
        :param account_id: Идентификатор счета.
        :return: Ответ сервера (объект MakeCashbackOperationResponseSchema)
        """
        request = MakeCashbackOperationRequestSchema(card_id=card_id, account_id=account_id)
        response = self.make_cashback_operation_api(request)
        return MakeCashbackOperationResponseSchema.model_validate_json(response.text)

    def make_transfer_operation(self, card_id: str, account_id: str) -> MakeTransferOperationResponseSchema:
        """
        Инициализация POST-запроса, подготовка тела запроса, получение ответа и возврат JSON ответа.
        :param card_id: Идентификатор карточки.
        :param account_id: Идентификатор счета.
        :return: Ответ сервера (объект MakeTransferOperationResponseSchema)
        """
        request = MakeTransferOperationRequestSchema(card_id=card_id, account_id=account_id)
        response = self.make_transfer_operation_api(request)
        return MakeTransferOperationResponseSchema.model_validate_json(response.text)

    def make_purchase_operation(self, card_id: str, account_id: str) -> MakePurchaseOperationResponseSchema:
        """
        Инициализация POST-запроса, подготовка тела запроса, получение ответа и возврат JSON ответа.
        :param card_id: Идентификатор карточки.
        :param account_id: Идентификатор счета.
        :return: Ответ сервера (объект MakePurchaseOperationResponseSchema)
        """
        request = MakePurchaseOperationRequestSchema(card_id=card_id, account_id=account_id)
        response = self.make_purchase_operation_api(request)
        return MakePurchaseOperationResponseSchema.model_validate_json(response.text)

    def make_bill_payment_operation(self, card_id: str, account_id: str) -> MakeBillPaymentOperationResponseSchema:
        """
        Инициализация POST-запроса, подготовка тела запроса, получение ответа и возврат JSON ответа.
        :param card_id: Идентификатор карточки.
        :param account_id: Идентификатор счета.
        :return: Ответ сервера (объект MakeBillPaymentOperationResponseSchema)
        """
        request = MakeBillPaymentOperationRequestSchema(card_id=card_id, account_id=account_id)
        response = self.make_bill_payment_operation_api(request)
        return MakeBillPaymentOperationResponseSchema.model_validate_json(response.text)

    def make_cash_withdrawal_operation(self, card_id: str, account_id: str) -> MakeCashWithdrawalOperationResponseSchema:
        """
        Инициализация POST-запроса, подготовка тела запроса, получение ответа и возврат JSON ответа.
        :param card_id: Идентификатор карточки.
        :param account_id: Идентификатор счета.
        :return: Ответ сервера (объект MakeCashWithdrawalOperationResponseSchema)
        """
        request = MakeCashWithdrawalOperationRequestSchema(card_id=card_id, account_id=account_id)
        response = self.make_cash_withdrawal_operation_api(request)
        return MakeCashWithdrawalOperationResponseSchema.model_validate_json(response.text)

def build_operations_gateway_http_client() -> OperationsGatewayHTTPClient:
    """
    Функция создает экземпляр OperationsGatewayHTTPClient с уже настроенным HTTP-клиентом.
    :return: Готовый к использованию экземпляр UsersGatewayHTTPClient.
    """
    return OperationsGatewayHTTPClient(client=build_gateway_http_client())

def build_operations_gateway_locust_http_client(environment: Environment) -> OperationsGatewayHTTPClient:
    """
    Функция создаёт экземпляр OperationsGatewayHTTPClient адаптированного под Locust.

    Клиент автоматически собирает метрики и передаёт их в Locust через хуки.
    Используется исключительно в нагрузочных тестах.

    :param environment: объект окружения Locust.
    :return: экземпляр OperationsGatewayHTTPClient с хуками сбора метрик.
    """
    return OperationsGatewayHTTPClient(client=build_gateway_locust_http_client(environment))