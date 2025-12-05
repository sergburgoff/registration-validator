from datetime import datetime, date
import re


class PhoneFormatError(Exception):
    """Ошибка формата телефонного номера"""


class RegistrationValidator:
    @staticmethod
    def check_age(birth_date: str) -> bool:
        birth_date = birth_date.strip()

        # В случае получения пустой строки, программа выдаст сообщение об ошибке, где скажет, что это поле не может
        # быть пустым
        if not birth_date:
            raise ValueError('Строка даты рождения не может быть пустой.')

        # Ответ на вопрос: В случае получения даты в формате отличном от d.m.Y, то получим эксепшен.
        # Таким образом в случае получения на вход данных "вчера" или "32 февраля", программа выдаст ошибку

        # На самом деле здесь еще нужна проверка, чтобы нельзя было ввести дату из будущего
        try:
            birth_date_from_str: date = datetime.strptime(birth_date, "%d.%m.%Y").date()
        except ValueError as e:
            raise ValueError('Некорректная дата рождения') from e

        today: date = date.today()
        current_age: int = today.year - birth_date_from_str.year

        if (today.month, today.day) < (birth_date_from_str.month, birth_date_from_str.day):
            current_age -= 1

        return current_age >= 18

    @staticmethod
    def clean_phone(phone: str) -> str:
        phone = phone.strip()
        if not phone:
            raise PhoneFormatError('Телефон не может быть пустой строкой.')

        digits: str = re.sub(r'\D', '', phone)

        if len(digits) < 11:
            raise PhoneFormatError('Введено слишком мало цифр в номере телефона')

        if not (digits.startswith('8') or digits.startswith('7')):
            raise PhoneFormatError('Неизвестный или неподдерживаемый код страны')

        national_number: str = digits[1:]

        if not (10 <= len(national_number) <= 15):
            raise PhoneFormatError('Неверная длина национального номера.')

        cleaned: str = f'+7{national_number}'

        return cleaned
