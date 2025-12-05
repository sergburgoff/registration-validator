from behave import *
from registration_validator import *


@given('birth date "{birthdate_str}"')
def step(context, birthdate_str: str) -> None:
    context.birthdate_str: str = birthdate_str


@given('phone number "{phone}"')
def step(context, phone: str) -> None:
    context.phone: str = phone


@given("birth date equal to today's date minus 18 years")
def step(context) -> None:
    today = date.today()
    birthday_18 = today.replace(year=(today.year - 18))
    context.birthdate_str = birthday_18.strftime('%d.%m.%Y')


@when('age is checked')
def step(context) -> None:
    context.is_adult: bool = RegistrationValidator.check_age(context.birthdate_str)


@when('phone is cleaned')
def step(context) -> None:
    try:
        context.clean_phone: str = RegistrationValidator.clean_phone(context.phone)
    except Exception as e:
        context.clean_phone = None
        context.exception = e


@then('the age is adulthood')
def step(context) -> None:
    assert context.is_adult == True, \
        f'Ожидалось, что пользователь совершеннолетний. Это не так.'


@then('the cleaned phone number is "{expected_phone}"')
def step(context, expected_phone: str) -> None:
    assert context.clean_phone == expected_phone, \
        f'Ожидаемый результат: {expected_phone}, получено: {context.clean_phone}'


@then('a PhoneFormatError message occurs')
def step(context) -> None:
    assert context.exception is not None, 'Ожидалась ошибка, но ее не произошло'
    assert isinstance(context.exception, PhoneFormatError), \
        f'Ожидалась ошибка PhoneFromatError, но получено {context.exception}'
