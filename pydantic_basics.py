from pydantic import BaseModel, Field, HttpUrl, EmailStr, ValidationError
from datetime import date
import uuid

class DocumentSchema(BaseModel):
    url: HttpUrl
    document: str

class UserSchema(BaseModel):
    id: str
    email: EmailStr
    last_name: str = Field(alias='lastName')
    first_name: str = Field(alias='firstName')
    middle_name: str = Field(alias='middleName')
    phone_number: str = Field(alias='phoneNumber')

class CardSchema(BaseModel):
    id: str = 'card-id' # значения заданы напрямую
    pin: str = '1234'
    cvv: str = '123'
    type: str = 'PHYSICAL'
    status: str = 'ACTIVE'
    account_id: str = Field(alias='accountId', default='account-id') # если не передано значение, присвоит default
    card_number: str = Field(alias='cardNumber', default='1234123412341234')
    card_holder:str = Field(alias='cardHolder', default='Alice Donovan')
    expiry_date: date = Field(alias='expiryDate', default=date(2027, 3, 25))
    payment_system: str = Field(alias='paymentSystem', default='VISA')

class AccountSchema(BaseModel):
    id: str = Field(default_factory=lambda: str(uuid.uuid4())) #ф-ия вызывается при создании объекта
    type: str = 'CREDIT_CARD'
    cards: list[CardSchema] = Field(default_factory=list) # пустой список по умолчанию, если ничего не передано
    status: str = 'ACTIVE'
    balance: float = 25000

    def get_account_name(self) -> str:
        return f'{self.status}:{self.type}'

# default - юзать когда значение фиксированно, default_factory - когда значение должно вычисляться.

# КАК СОЗДАВАТЬ ЭКЗЕМПЛЯРЫ ACCOUNTSCHEMA

# Инициализация через аргументы.
account_default_model = AccountSchema(
    id='account-id',
    type='CREDIT_CARD',
    cards=[
        CardSchema(
            id="card-id",
            pin="1234",
            cvv="123",
            type="PHYSICAL",
            status="ACTIVE",
            accountId="account-id",
            cardNumber="1234123412341234",
            cardHolder="Alise Smith",
            expiryDate=date(2027, 3, 25),
            paymentSystem="VISA"
        )
    ],
    status='ACTIVE',
    balance=100.67
)
print('Account default model:', account_default_model)

# Инициализация через dict (распаковка словаря).

account_dict = {
    "id": "account-id",
    "type": "CREDIT_CARD",
    # Добавили ключ cards
    "cards": [
        {
            "id": "card-id",
            "pin": "1234",
            "cvv": "123",
            "type": "PHYSICAL",
            "status": "ACTIVE",
            "accountId": "account-id",
            "cardNumber": "1234123412341234",
            "cardHolder": "Alise Smith",
            "expiryDate": "2027-03-25",
            "paymentSystem": "VISA"
        }
    ],
    "status": "ACTIVE",
    "balance": 777.11,
}
account_dict_model = AccountSchema(**account_dict)
print('Account dict model:', account_dict_model)

# Инициализация через JSON

account_json = """
{
    "id": "account-id",
    "type": "CREDIT_CARD",
    "cards": [
        {
            "id": "card-id",
            "pin": "1234",
            "cvv": "123",
            "type": "PHYSICAL",
            "status": "ACTIVE",
            "accountId": "account-id",
            "cardNumber": "1234123412341234",
            "cardHolder": "Alise Smith",
            "expiryDate": "2027-03-25",
            "paymentSystem": "VISA"
        }
    ],
    "status": "ACTIVE",
    "balance": 777.11
}
"""
account_json_model = AccountSchema.model_validate_json(account_json)
print('Account JSON model:', account_json_model)


# Обратная конвертация из модели в JSON (из модели-схемы в dict или json)
# print(account_dict_model.model_dump()) # python-стиль по умолчанию (snake_case)
# print(account_dict_model.model_dump(by_alias=True)) # возвращает camelCase, который указан в Field в модели.

# alias_generator для автоматического преобразования
# Если в API все поля приходят в camelCase, то вместо того, чтобы указывать alias вручную для каждого поля, можно
# автоматизировать процесс с помощью alias_generator

try:
    tariff = DocumentSchema(
        url='localhost',
        document='document-data'
    )
except ValidationError as error:
    print(error)
    print(error.errors())
