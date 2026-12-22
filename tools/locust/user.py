from locust import User, between

class LocustBaseUser(User):
    """
    Базовый виртуальный пользователь, от которого наследуются все сценарии.
    Содержит общие настройки, которые могут быть переопределены в сценариях при необходимости.
    """
    host = 'localhost'
    wait_time = between(1, 3)
    abstract = True