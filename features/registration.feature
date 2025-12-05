Feature: User's age and phone number validation

Scenario: A user is an adult and their phone is correct
  Given birth date "20.06.1999"
  And phone number "8 (999) 123-44-55"
  When age is checked
  And phone is cleaned
  Then the age is adulthood
  And the cleaned phone number is "+79991234455"

  # Отвечая на вопрос: да, система пропустит этот случай как совершеннолетнего
  # За проверку возраста отвечает простое вычетание, так что в итоге получится 18
Scenario: A user turns 18 today
  Given birth date equal to today's date minus 18 years
  When age is checked
  Then the age is adulthood

Scenario: A phone number from another country has been entered
  Given phone number "+58 123-44-55"
  When phone is cleaned
  Then a PhoneFormatError message occurs

  # Проврека граничного случия: ровно 15 чисел в номере телефона
  Scenario: A phone number has exactly 15 symbols after country code
    Given phone number "+7 999 123456791234"
    When phone is cleaned
    Then the cleaned phone number is "+7999123456791234"

  # Проверка граничного случия: 9 чисел в номере телефона
  Scenario: A phone number has exactly 9 symbols after country code
    Given phone number "+7 123456789"
    When phone is cleaned
    Then a PhoneFormatError message occurs