from pydantic import BaseModel, EmailStr, Field
import time

class UserSchema(BaseModel):
    """
    Модель пользователя.
    """
    id: str = 'user-id'
    email: EmailStr = Field(default=f'user{time.time()}@example.com')
    last_name: str = Field(alias='lastName', default='lastname')
    first_name: str = Field(alias='firstName', default='firstname')
    middle_name: str = Field(alias='middleName', default='lastname')
    phone_number: str = Field(alias='phoneNumber', default='+70000000000')

class CreateUserRequestSchema(BaseModel):
    """
    Модель запроса на создание пользователя.
    """
    email: EmailStr
    last_name: str = Field(alias='lastName')
    first_name: str = Field(alias='firstName')
    middle_name: str = Field(alias='middleName')
    phone_number: str = Field(alias='phoneNumber')

class CreateUserResponseSchema(BaseModel):
    """
    Модель ответа с данными созданного пользователя.
    """
    user: UserSchema