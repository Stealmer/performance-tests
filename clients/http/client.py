from httpx import Client, URL, QueryParams, Response
from typing import Any

class HTTPClient:
    """
    Базовый HTTP API клиент, принимающий объект httpx.Client.

    :param client: Экземпляр httpx.Client для выполнения http-запросов
    """
    def __init__(self, client: Client) -> None:
        self.client = client

    def get(self, url: URL | str, params: QueryParams | None = None) -> Response:
        """
        Выполняет GET-запрос.
        :param url: URL-адрес эндпоинта.
        :param params: GET-параметры запроса.
        :return: Объект Response с данными ответа
        """
        return self.client.get(url, params=params)

    def post(self, url: URL | str, json: Any | None = None) -> Response:
        """
        Выполняет POST-запрос
        :param url: URL-адрес эндпоинта.
        :param json: Данные в формате JSON.
        :return: Объект Response с данными ответа.
        """
        return self.client.post(url, json=json)
