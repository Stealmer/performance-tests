from httpx import Response
from typing import TypedDict
from clients.http.client import HTTPClient

class IssueVirtualCardDict(TypedDict):
    userId: str
    accountId: str

class PhysicalVirtualCardDict(TypedDict):
    userId: str
    accountId: str

class CardsGatewayHTTPClient(HTTPClient):
    """
    Клиент для взаимодействия с /api/v1/cards сервиса http-gateway.
    """

    def create_issue_virtual_card_api(self, request: IssueVirtualCardDict) -> Response:
        """
        Создание новой виртуальной карты.
        :param request: Словарь с данными userId и accountId пользователя.
        :return: Ответ от сервера (объект httpx.Response).
        """
        self.post('/api/v1/cards/issue-virtual-card', json=request)

    def create_issue_physical_card_api(self, request: PhysicalVirtualCardDict) -> Response:
        """
        Создание новой физической карты.
        :param request: Словарь с данными userId и accountId пользователя.
        :return: Ответ от сервера (объект httpx.Response).
        """
        return self.post('/api/v1/cards/issue-physical-card', json=request)