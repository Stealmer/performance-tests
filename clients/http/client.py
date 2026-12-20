from httpx import Client, URL, QueryParams, Response
from typing import Any, TypedDict

# Тип расширений, которые можно передать в запрос
# В нашем случае мы используем только параметр "route", но можно добавить и другие
class HTTPClientExtensions(TypedDict, total=False):
    route: str

class HTTPClient:
    """
    Базовый HTTP API клиент, принимающий объект httpx.Client.

    :param client: Экземпляр httpx.Client для выполнения http-запросов
    """
    def __init__(self, client: Client) -> None:
        self.client = client

    def get(
            self,
            url: URL | str,
            params: QueryParams | None = None,
            extensions: HTTPClientExtensions | None = None # Добавили поддержку extensions
    ) -> Response:
        """
        Выполняет GET-запрос.
        :param extensions: Дополнительные данные, передаваемые через HTTPX
        :param url: URL-адрес эндпоинта.
        :param params: GET-параметры запроса.
        :return: Объект Response с данными ответа
        """
        return self.client.get(url, params=params, extensions=extensions)  # Передаём extensions в httpx.Client

    def post(
            self, url: URL | str,
            json: Any | None = None,
            extensions: HTTPClientExtensions | None = None
    ) -> Response:
        """
        Выполняет POST-запрос
        :param extensions: Дополнительные данные, передаваемые через HTTPX extensions.
        :param url: URL-адрес эндпоинта.
        :param json: Данные в формате JSON.
        :return: Объект Response с данными ответа.
        """
        return self.client.post(url=url, json=json, extensions=extensions) # extensions передаётся в httpx.Client
