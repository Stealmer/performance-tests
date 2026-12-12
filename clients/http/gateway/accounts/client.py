from clients.http.client import HTTPClient
from clients.http.gateway.client import build_gateway_http_client
from httpx import Response, QueryParams
from typing import TypedDict
from clients.http.gateway.cards.client import CardDict


class AccountDict(TypedDict):
    """
    Описание структуры счета.
    """
    id: str
    type: str
    cards: list[CardDict]
    status: str
    balance: float


class GetAccountsQueryDict(TypedDict):
    """
    Структура данных для получения списка счетов пользователя.
    """
    userId: str

class GetAccountsResponseDict(TypedDict):
    """
    Описание структуры ответа получения счетов.
    """
    accounts: list[AccountDict]

class OpenDepositAccountRequestDict(TypedDict):
    """
    Структура данных для открытия депозитного счета.
    """
    userId: str

class OpenDepositAccountResponseDict(TypedDict):
    """
    Описание структуры ответа для создания депозитного счета.
    """
    account: AccountDict

class OpenSavingsAccountRequestDict(TypedDict):
    """
    Структура данных для открытия сберегательного счета.
    """
    userId: str

class OpenSavingsAccountResponseDict(TypedDict):
    """
    Описание структуры ответа для создания сберегательного счета.
    """
    account: AccountDict

class OpenDebitCardAccountRequestDict(TypedDict):
    """
    Структура данных для открытия дебетового счета.
    """
    userId: str

class OpenDebitCardAccountResponseDict(TypedDict):
    """
    Описание структуры ответа для создания дебетового счета.
    """
    account: AccountDict

class OpenCreditCardAccountRequestDict(TypedDict):
    """
    Структура данных для открытия кредитного счета.
    """
    userId: str

class OpenCreditCardAccountResponseDict(TypedDict):
    """
    Описание структуры ответа для создания кредитного счета.
    """
    account: AccountDict


class AccountsGatewayHTTPClient(HTTPClient):
    """
    Клиент для взаимодействия с эндпоинтом /api/v1/accounts сервиса http-gateway.
    """
    def get_accounts_api(self, query: GetAccountsQueryDict) -> Response:
        """
        Выполняет GET-запрос на получение списка счетов пользователя.
        :param query: Словарь с параметрами запроса {'user': '123'}
        :return: Объект httpx.Response с данными о счетах.
        """
        return self.get('/api/v1/accounts', params=QueryParams(**query))

    def open_deposit_account_api(self, request: OpenDepositAccountRequestDict) -> Response:
        """
        Выполняет POST-запрос для открытия депозитного счёта.
        :param request: Словарь с userId.
        :return: Объект httpx.Response с результатом операции.
        """
        return self.post('api/v1/accounts/open-deposit-account', json=request)

    def open_savings_account_api(self, request: OpenSavingsAccountRequestDict) -> Response:
        """
        Выполняет POST-запрос для открытия сберегательного счёта.
        :param request: Словарь с userId.
        :return: Объект httpx.Response с результатом операции.
        """
        return self.post('api/v1/accounts/open-savings-account', json=request)

    def open_debit_card_account_api(self, request: OpenDebitCardAccountRequestDict) -> Response:
        """
        Выполняет POST-запрос для открытия дебетового счёта.
        :param request: Словарь с userId.
        :return: Объект httpx.Response с результатом операции.
        """
        return self.post('api/v1/accounts/open-debit-card-account', json=request)

    def open_credit_card_account_api(self, request: OpenCreditCardAccountRequestDict) -> Response:
        """
        Выполняет POST-запрос для открытия кредитного счёта.
        :param request: Словарь с userId.
        :return: Объект httpx.Response с результатом операции.
        """
        return self.post('api/v1/accounts/open-credit-card-account', json=request)

    def get_accounts(self, user_id: str) -> GetAccountsResponseDict:
        query = GetAccountsQueryDict(userId=user_id)
        response = self.get_accounts_api(query)
        return response.json()

    def open_deposit_account(self, user_id) -> OpenDepositAccountResponseDict:
        request = OpenDepositAccountRequestDict(userId=user_id)
        response = self.open_deposit_account_api(request)
        return response.json()

    def open_savings_account(self, user_id) -> OpenSavingsAccountResponseDict:
        request = OpenSavingsAccountRequestDict(userId=user_id)
        response = self.open_savings_account_api(request)
        return response.json()

    def open_debit_card_account(self, user_id) -> OpenDebitCardAccountResponseDict:
        request = OpenDebitCardAccountRequestDict(userId=user_id)
        response = self.open_debit_card_account_api(request)
        return response.json()

    def open_credit_card_account(self, user_id) -> OpenCreditCardAccountResponseDict:
        request = OpenCreditCardAccountRequestDict(userId=user_id)
        response = self.open_credit_card_account_api(request)
        return response.json()

def build_accounts_gateway_http_client() -> AccountsGatewayHTTPClient:
    """
    Функция создает экземпляр AccountsGatewayHTTPClient с уже настроенным HTTP-клиентом.
    :return: Готовый к использованию AccountsGatewayHTTPClient.
    """
    return AccountsGatewayHTTPClient(client=build_gateway_http_client())